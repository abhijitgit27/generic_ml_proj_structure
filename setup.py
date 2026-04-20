from setuptools import find_packages,setup

# user defined function to get all requirements dynamically
# function returns a list of string
def get_requirements(file_path:str)->list[str]:
    """
    This function will return the list of requirements
    """

    requirements = [] # empty list

    with open(file_path) as file_obj:
        requirements = file_obj.readlines()
        # replace \n since newline in requirements.txt with blank ie ""
        # list comprehension
        requirements = [req.replace("\n", "")    for req in requirements]

        # don't include "-e ." which is present in requirements.txt file while reading
        if "-e ." in requirements:
            requirements.remove("-e .")

        # return requirements
        return requirements


# do setup here in setup function
setup(
    name="generic_ml_proj",
    version="0.0.1",
    author= "Abhijit Kambli",
    packages= find_packages(), # calling find_packages() func to find packages reqd automatically
    #install_requires= ["pandas", "numpy", "seaborn","matplotlib"] # automatically installs all libraries
    install_requires= get_requirements("requirements.txt")

)