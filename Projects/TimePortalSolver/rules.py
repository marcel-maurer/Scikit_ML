"""Small event solver for a Chronoportals-inspired lattice prototype.

A and B preserve the travel direction. A→B adds the signed time offset;
B→A subtracts it. A zero offset is a purely spatial jump. Search one probe and at most one backward passage
per history. Independent particles (jinn) are deliberately not generated.
"""

from dataclasses import dataclass

DIRECTIONS = ((1, 0), (0, 1), (-1, 0), (0, -1))
KINDS = ('PROBE', 'MIRROR', 'WALL', 'PORTAL_A', 'PORTAL_B', 'TARGET', 'DRAIN')
SINGLETONS = {'PROBE', 'PORTAL_A', 'PORTAL_B'}
Cell = tuple[int, int]


@dataclass(frozen=True)
class Piece:
    kind: str
    cell: Cell
    rotation: int = 0


@dataclass(frozen=True)
class History:
    tracks: dict
    events: tuple
    reaches_target: bool
    retro: bool


def _index(width, height, pieces):
    cells = {}
    singles = {}
    for piece in pieces:
        x, y = piece.cell
        if piece.kind not in KINDS or not (0 <= x < width and 0 <= y < height):
            raise ValueError('Ein Spielfeldteil liegt außerhalb des Rasters oder ist unbekannt.')
        if piece.cell in cells:
            raise ValueError(f'Feld {piece.cell} ist doppelt belegt.')
        cells[piece.cell] = piece
        if piece.kind in SINGLETONS:
            if piece.kind in singles:
                raise ValueError('Pro Brett gibt es nur eine Sonde und je ein Portal A und B.')
            singles[piece.kind] = piece
    if 'PROBE' not in singles:
        raise ValueError('Platziere zuerst eine Startsonde.')
    return cells, singles


def _trace(width, height, cells, singles, delay, horizon, guess):
    probe = singles['PROBE']
    a, b = singles.get('PORTAL_A'), singles.get('PORTAL_B')
    arrivals = {0: [('Sonde', probe.cell, DIRECTIONS[probe.rotation % 4])]}
    tracks, events, active = {}, [], {}
    matched = False
    if guess is not None:
        at, direction = guess
        exit_piece = a if delay > 0 else b
        arrivals.setdefault(at, []).append(('Älteres Ich', exit_piece.cell, direction))
        events.append((at, exit_piece.kind, exit_piece.cell, 'Älteres Ich'))
    hit = False

    for tick in range(min(0, guess[0]) if guess else 0, horizon + 1):
        active.update((key, (cell, velocity)) for key, cell, velocity in arrivals.pop(tick, ()))
        if not active and not arrivals:
            break
        for key, (cell, velocity) in active.items():
            tracks.setdefault(key, []).append((tick, cell))
        if tick == horizon:
            break

        future = {}
        for key, (cell, velocity) in active.items():
            dx, dy = velocity
            dest = cell[0] + dx, cell[1] + dy
            if not (0 <= dest[0] < width and 0 <= dest[1] < height):
                events.append((tick + 1, 'OUT', cell, key))
                continue
            piece = cells.get(dest)
            if piece and piece.kind == 'WALL':
                future[key] = cell, (-dx, -dy)
                events.append((tick + 1, 'WALL', dest, key))
            else:
                future[key] = dest, velocity

        # A head-on pair sharing a cell scatters at right angles, as in HPP.
        if len(future) == 2:
            (k1, (p1, d1)), (k2, (p2, d2)) = tuple(future.items())
            if p1 == p2 and d1 == (-d2[0], -d2[1]):
                future[k1] = p1, (-d1[1], d1[0])
                future[k2] = p2, (-d2[1], d2[0])
                events.append((tick + 1, 'COLLISION', p1, ''))

        active = {}
        for key, (cell, velocity) in future.items():
            piece = cells.get(cell) if cell != active_cell(tracks, key) else None
            if piece is None:
                active[key] = cell, velocity
            elif piece.kind in {'TARGET', 'DRAIN'}:
                tracks[key].append((tick + 1, cell))
                events.append((tick + 1, piece.kind, cell, key))
                hit = hit or piece.kind == 'TARGET'
            elif piece.kind == 'MIRROR':
                dx, dy = velocity
                direction = (-dy, -dx) if piece.rotation % 2 else (dy, dx)
                active[key] = cell, direction
                events.append((tick + 1, 'MIRROR', cell, key))
            elif piece.kind in {'PORTAL_A', 'PORTAL_B'} and a is not None and b is not None:
                shift = delay if piece.kind == 'PORTAL_A' else -delay
                destination = b.cell if piece.kind == 'PORTAL_A' else a.cell
                event_tick = tick + 1
                if shift < 0:
                    if matched or key != 'Sonde' or guess != (event_tick + shift, velocity):
                        return None
                    matched = True
                    tracks[key].append((event_tick, cell))
                    events.append((event_tick, 'PAST', cell, key))
                elif shift > 0:
                    tracks[key].append((event_tick, cell))
                    events.append((event_tick, 'FUTURE', cell, key))
                    arrive = event_tick + shift
                    if arrive <= horizon:
                        arrivals.setdefault(arrive, []).append((key, destination, velocity))
                else:
                    # Arrive at the other mouth at the same tick; the next
                    # movement leaves that mouth instead of retriggering it.
                    active[key] = destination, velocity
                    events.append((event_tick, 'TELEPORT', destination, key))
            else:
                active[key] = cell, velocity
    if guess is not None and not matched:
        return None
    return History({key: tuple(points) for key, points in tracks.items()},
                   tuple(sorted(events)), hit, matched)


def active_cell(tracks, key):
    return tracks[key][-1][1]


def solve(width, height, pieces, delay=12, horizon=48):
    """Return bounded self-consistent histories, not just paths reaching the goal."""
    if type(delay) is not int or type(horizon) is not int or not (-40 <= delay <= 40 and 8 <= horizon <= 96):
        raise ValueError('Zeitsprung und Suchfenster liegen außerhalb des Prototyp-Bereichs.')
    cells, singles = _index(width, height, pieces)
    guesses = [None]
    if delay and {'PORTAL_A', 'PORTAL_B'} <= singles.keys():
        offset = abs(delay)
        guesses += [(tick, direction) for tick in range(1 - offset, horizon - offset + 1)
                    if tick >= -horizon for direction in DIRECTIONS]
    histories = []
    for guess in guesses:
        result = _trace(width, height, cells, singles, delay, horizon, guess)
        if result is not None:
            histories.append(result)
    return sorted(histories, key=lambda history: (not history.reaches_target, not history.retro))
