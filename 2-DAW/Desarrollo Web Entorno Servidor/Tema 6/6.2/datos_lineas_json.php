<?php
// César Valverde Pardo
header('Content-Type: application/json; charset=UTF-8');

$lineas = [
    ['cod' => 1, 'nombre' => 'Tren'],
    ['cod' => 2, 'nombre' => 'Barco'],
    ['cod' => 3, 'nombre' => 'Avión'],
    ['cod' => 4, 'nombre' => 'Motocicleta']
];

echo json_encode($lineas);
