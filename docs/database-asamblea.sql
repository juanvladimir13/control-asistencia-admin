create table tutor
(
    id        serial primary key,
    carnet    varchar(10) not null,
    nombres   varchar(50) not null,
    apellidos varchar(50) not null,
    celular   varchar(15) not null,
    rfid      varchar(15),
    unique (carnet)
);

create table hijo
(
    id        serial primary key,
    nombres   varchar(50) not null,
    apellidos varchar(50) not null,
    carnet    varchar(10)
);

create table tarjeta
(
    id       serial primary key,
    gestion  smallint   not null default EXTRACT(YEAR FROM CURRENT_DATE),
    numero   varchar(5) not null,
    tutor_id int        not null,
    unique (gestion, tutor_id),
    foreign key (tutor_id) references tutor (id)
);

create table tarjeta_hijo
(
    id         serial primary key,
    curso      varchar(10) not null,
    paralelo   varchar(1)  not null,
    nivel      varchar(9)  not null,
    tarjeta_id int         not null,
    hijo_id    int         not null,
    unique (tarjeta_id, hijo_id),
    foreign key (hijo_id) references hijo (id),
    foreign key (tarjeta_id) references tarjeta (id)
);

create table planilla
(
    id             serial primary key,
    fecha          date         not null default CURRENT_DATE,
    detalle        varchar(150) not null,
    hora_inicio    time         not null,
    min_tolerancia smallint     not null default 15
);

create table planilla_detalle
(
    id           serial primary key,
    hora_ingreso time,
    estado       varchar(1) not null default 'F',
    planilla_id  int        not null,
    tutor_id     int        not null,
    unique (planilla_id, tutor_id),
    foreign key (planilla_id) references planilla (id),
    foreign key (tutor_id) references tutor (id)
);

