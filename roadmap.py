roadmaps = {

    "AI Engineer": [

        "Week 1 : Python Revision",

        "Week 2 : NumPy & Pandas",

        "Week 3 : Machine Learning",

        "Week 4 : Deep Learning",

        "Week 5 : PyTorch",

        "Week 6 : MONAI",

        "Week 7 : Medical Image Segmentation",

        "Week 8 : Final AI Project"
    ],

    "Full Stack Developer": [

        "Week 1 : HTML",

        "Week 2 : CSS",

        "Week 3 : JavaScript",

        "Week 4 : React",

        "Week 5 : Flask",

        "Week 6 : SQL",

        "Week 7 : API Development",

        "Week 8 : Final Website"
    ]
}


def generate_roadmap(career):

    return roadmaps.get(career, [])