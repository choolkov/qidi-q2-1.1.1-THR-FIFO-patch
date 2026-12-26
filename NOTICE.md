# Уведомления о лицензии и происхождении

## Лицензия

Copyright (C) 2026 choolkov.

Оригинальные файлы этого репозитория и включённые в него бинарники
распространяются под GNU General Public License v3 (или, по вашему выбору,
любой более поздней версией) — см. `LICENSE`.

## Стоковый бинарник `QD_Q2_THR`

**Неизмененный** стоковый бинарник платы тулхеда: 34 780 байт, SHA-256
`e114de22c629167381b68eb6e477b2a8dc93ee98fb2fbdb3c828f95a224c8f8b`.

- Источник: [релиз QIDI Q2_V1.1.1](https://github.com/QIDITECH/QIDI_Q2/releases/tag/Q2_V1.1.1),
  архив `Q2_V1.1.1.zip`, участник `QD_Q2_THR`.
- Правообладатель: QIDITECH / QIDI; лицензия GPL-3.0 —
  <https://github.com/QIDITECH/QIDI_Q2/blob/main/LICENSE>.
- Соответствующий исходный код (Corresponding Source, GPLv3 §6):
  <https://github.com/QIDITECH/QIDI_Q2/tree/Q2_V1.1.1>,
  <https://github.com/QIDITECH/klipper>.

Файл используется для отката и самостоятельной сборки патча; после прошивки
патчем сам по себе на принтер не прошивается.

## Патченый бинарник `QD_Q2_THR_1.0.5_TLTG_FIFO_v1.bin`

**Модифицированная версия** `QD_Q2_THR` (дата публикации модификации:
2026-12-26; см. также историю коммитов). Изменены 4 полуслова в
`lis2dw_query`; точки патча описаны в `patches/q2-thr-lis2dw-fifo-v1.json` и
`patches/q2-thr-lis2dw-fifo-v1.patch`, сборка — `tools/patch_thr.py`.
Исправление соответствует апстрим-фиксу Klipper
[`6269dda56bb7`](https://github.com/Klipper3d/klipper/commit/6269dda56bb7c08263153b18715d08e2d964bcab)
(GPL-3.0).

- Размер: 34 780 байт, SHA-256:
  `55e37585530c9d41eb185fa3903fc4063d00bc85613ce2610dbba8c564e69814`.
- Corresponding Source: перечисленные выше исходники QIDI вместе с файлами
  патча в этом репозитории.
