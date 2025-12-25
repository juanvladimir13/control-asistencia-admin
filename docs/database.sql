create table permiso
(
    id     serial primary key,
    motivo varchar(35) not null
);

create table persona
(
    id            serial primary key,
    nombres       varchar(50) not null,
    apellidos     varchar(50) not null,
    celular       varchar(15),
    rfid          varchar(10),
    codigo_acceso varchar(26)
);

create table grupo
(
    id          serial primary key,
    nombre      varchar(25) not null,
    descripcion varchar(75),
    unique (nombre)
);

create table grupo_persona
(
    id         serial primary key,
    grupo_id   int not null,
    persona_id int not null,
    foreign key (grupo_id) references grupo (id) on delete cascade,
    foreign key (persona_id) references persona (id),
    unique (grupo_id, persona_id)
);

create table planilla
(
    id             serial primary key,
    fecha          date        not null default CURRENT_DATE,
    min_tolerancia int         not null default 15,
    ubicacion      varchar(35) not null,
    descripcion    varchar(50) not null,
    hora_ingreso   time        not null,
    hora_salida    time        not null,
    grupo_id       int         not null,
    foreign key (grupo_id) references grupo_id (id)
);

create table planilla_detalle
(
    id           serial primary key,
    hora_ingreso time,
    hora_salida  time,
    estado       varchar(1) not null default 'F',
    persona_id   int        not null,
    planilla_id  int        not null,
    permiso_id   int,
    update_at    TIMESTAMP           default CURRENT_TIMESTAMP,
    unique (planilla_id, persona_id),
    foreign key (persona_id) references persona (id),
    foreign key (planilla_id) references planilla (id) on delete cascade,
    foreign key (permiso_id) references permiso (id)
);
