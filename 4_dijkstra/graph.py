# Lista sencilla de estaciones de la universidad, con distancia euclidiana entre cada par (grafo no completo)
TM_BOGOTA = {
    "Suba": {
        "Américas": 4.46,
        "Sur": 18.52,
        "Usme": 23.93,
        "UNAL": 12.23,
        "Calle 72": 10.4,
        "Norte": 5.42,
    },
    "Américas": {
        "Suba": 4.46,
        "UNAL": 8.77,
        "Universidades": 12.59,
    },
    "Sur": {
        "Suba": 18.52,
        "Norte": 22.13,
        "UNAL": 10.49,
    },
    "Usme": {
        "Suba": 23.93,
        "UNAL": 12.18,
        "Calle 72": 15.37,
    },
    "Universidades": {
        "Américas": 12.59,
        "Norte": 16.75,
        "Calle 72": 5.97,
    },
    "Calle 72": {
        "Suba": 10.4,
        "Usme": 15.37,
        "Universidades": 5.97,
    },
    "Norte": {
        "Suba": 5.42,
        "Sur": 22.13,
        "UNAL": 13.79,
        "Universidades": 16.75,
    },
    "UNAL": {
        "Suba": 12.23,
        "Américas": 8.77,
        "Sur": 10.49,
        "Usme": 12.18,
        "Norte": 13.79,
    },
}
