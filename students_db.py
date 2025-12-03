import json 

students = [

    {

        "student_id": "1", 

        "name":"Rafael Salgues",

        "place": "IFPE",

        "Description": "",

        "workload": "8h",

        "conclusion": "2025/12/02",

        "professor": "Gilson José",

        "responsible technician": "Jaciara Marques"

    },

        {

        "student_id": "2", 

        "name":"Maria Joaquina",

        "place": "Pina",

        "Description": "",

        "workload": "4h",

        "conclusion": "2026/02/02",

        "professor": "Alberto Roberto",

        "responsible technician": "Jaciara Marques"

    },

        {

        "student_id": "3", 

        "name":"Rodolfo Lima",

        "place": "Boa Viagem",

        "Description": "",

        "workload": "18h",

        "conclusion": "2025/10/02",

        "professor": "Gilson José",

        "responsible technician": "Jaciara Marques"

    }

]

json_strings = json.dumps(students, indent=4)