# ============================================================
# SKILL NORMALIZATION
# ============================================================
#
# Converts different names/representations of the same
# technical skill into one canonical skill name.
#
# Example:
#   "Apache Kafka"       -> "Kafka"
#   "IBM Terraform"      -> "Terraform"
#   "React.js"           -> "React"
#   "ReactJS"            -> "React"
#   "Spring Boot"        -> "Spring Framework"
#   "REST API"           -> "RESTful API"
#
# ============================================================


SKILL_ALIASES = {

    # ========================================================
    # CLOUD
    # ========================================================

    "microsoft azure software": "Azure",
    "amazon web services aws software": "AWS",

    # AWS variants
    "amazon web services": "AWS",
    "aws": "AWS",

    # Azure variants
    "microsoft azure": "Azure",


    # ========================================================
    # PROGRAMMING LANGUAGES
    # ========================================================

    "oracle java": "Java",

    "java": "Java",

    "c programming language": "C",

    "c++": "C++",

    "c#": "C#",

    "r": "R",

    "go": "Go",

    "golang": "Go",

    "visual basic": "Visual Basic",

    "microsoft visual basic": "Visual Basic",

    "microsoft visual basic for applications vba": "VBA",

    "vba": "VBA",

    "python": "Python",

    "javascript": "JavaScript",

    "typescript": "TypeScript",


    # ========================================================
    # DATABASES / SQL
    # ========================================================

    "structured query language sql": "SQL",

    "sql": "SQL",

    "relational database management system software": "RDBMS",

    "transact-sql": "Transact-SQL",

    "transact sql": "Transact-SQL",

    "microsoft sql server": "Microsoft SQL Server",

    "microsoft sql server integration services ssis":
        "SQL Server Integration Services",

    "microsoft sql server reporting services ssrs":
        "SQL Server Reporting Services",


    # ========================================================
    # WEB TECHNOLOGIES
    # ========================================================

    "cascading style sheets css": "CSS",

    "css": "CSS",

    "hypertext markup language html": "HTML",

    "html": "HTML",

    "extensible markup language xml": "XML",

    "xml": "XML",

    "javascript object notation json": "JSON",

    "json": "JSON",


    # ========================================================
    # FRONTEND FRAMEWORKS / LIBRARIES
    # ========================================================

    "google angular": "Angular",

    "angular": "Angular",

    "react.js": "React",

    "reactjs": "React",

    "react js": "React",

    "react": "React",

    "vue.js": "Vue.js",

    "vuejs": "Vue.js",

    "vue js": "Vue.js",

    "vue": "Vue.js",


    # ========================================================
    # BACKEND / JAVA FRAMEWORKS
    # ========================================================

    "spring framework": "Spring Framework",

    "spring boot": "Spring Framework",

    "spring mvc": "Spring Framework",

    "spring cloud": "Spring Framework",

    "node.js": "Node.js",

    "nodejs": "Node.js",

    "node js": "Node.js",


    # ========================================================
    # API / WEB SERVICES
    # ========================================================

    "rest api": "RESTful API",

    "rest apis": "RESTful API",

    "restful api": "RESTful API",

    "restful services": "RESTful API",

    "rest web services": "RESTful API",


    # ========================================================
    # DEVOPS / SCRIPTING
    # ========================================================

    "microsoft powershell": "PowerShell",

    "powershell": "PowerShell",

    "ansible software": "Ansible",

    "ansible": "Ansible",

    "jenkins ci": "Jenkins",

    "jenkins": "Jenkins",

    "shell script": "Shell script",

    "shell scripting": "Shell script",

    "unix shell": "UNIX Shell",

    "unix": "UNIX",

    "linux": "Linux",


    # ========================================================
    # INFRASTRUCTURE / DEVOPS
    # ========================================================

    "ibm terraform": "Terraform",

    "terraform": "Terraform",

    "docker": "Docker",

    "kubernetes": "Kubernetes",

    "k8s": "Kubernetes",


    # ========================================================
    # APACHE TECHNOLOGIES
    # ========================================================

    "apache kafka": "Kafka",

    "kafka": "Kafka",

    "apache hadoop": "Hadoop",

    "hadoop": "Hadoop",

    "apache maven": "Maven",

    "maven": "Maven",

    "apache airflow": "Airflow",

    "airflow": "Airflow",

    "apache cassandra": "Cassandra",

    "cassandra": "Cassandra",

    "apache hive": "Hive",

    "hive": "Hive",

    "apache subversion svn": "SVN",

    "svn": "SVN",

    "apache spark": "Spark",

    "spark": "Spark",

    "apache tomcat": "Tomcat",

    "tomcat": "Tomcat",


    # ========================================================
    # AWS TECHNOLOGIES
    # ========================================================

    "amazon web services aws cloudformation":
        "AWS CloudFormation",

    "aws cloudformation":
        "AWS CloudFormation",

    "amazon web services aws sagemaker":
        "AWS SageMaker",

    "aws sagemaker":
        "AWS SageMaker",

    "amazon elastic compute cloud ec2":
        "Amazon EC2",

    "amazon ec2":
        "Amazon EC2",

    "amazon redshift":
        "Amazon Redshift",

    "amazon dynamodb":
        "Amazon DynamoDB",


    # ========================================================
    # MICROSOFT TECHNOLOGIES
    # ========================================================

    "microsoft azure data factory":
        "Azure Data Factory",

    "azure data factory":
        "Azure Data Factory",

    "microsoft azure devops services":
        "Azure DevOps",

    "azure devops":
        "Azure DevOps",

    "microsoft power bi":
        "Power BI",

    "power bi":
        "Power BI",

    "microsoft .net framework":
        ".NET",

    "microsoft asp.net":
        "ASP.NET",

    "microsoft active server pages asp":
        "ASP",


    # ========================================================
    # ORACLE
    # ========================================================

    "oracle java 2 platform enterprise edition j2ee":
        "J2EE",

    "j2ee":
        "J2EE",


    # ========================================================
    # DATA SCIENCE / MACHINE LEARNING
    # ========================================================

    "the mathworks matlab":
        "MATLAB",

    "matlab":
        "MATLAB",

    "numpy":
        "NumPy",

    "pytorch":
        "PyTorch",

    "pyspark":
        "PySpark",

    "hugging face":
        "Hugging Face",

    "langchain":
        "LangChain",


    # ========================================================
    # BI / ANALYTICS
    # ========================================================

    "google looker analytics":
        "Looker",

    "looker":
        "Looker",

    "google analytics":
        "Google Analytics",

    "microsoft power bi":
        "Power BI",


    # ========================================================
    # ENTERPRISE SOFTWARE
    # ========================================================

    "salesforce software":
        "Salesforce",

    "salesforce":
        "Salesforce",

    "informatica software":
        "Informatica",

    "informatica":
        "Informatica",

    "sap software":
        "SAP",

    "sap":
        "SAP",


    # ========================================================
    # ADOBE
    # ========================================================

    "adobe creative cloud software":
        "Adobe Creative Cloud",

    "adobe photoshop":
        "Adobe Photoshop",

    "adobe illustrator":
        "Adobe Illustrator",

    "adobe acrobat":
        "Adobe Acrobat",


    # ========================================================
    # MOBILE / OPERATING SYSTEMS
    # ========================================================

    "google android":
        "Android",

    "android":
        "Android",

    "apple macos":
        "macOS",

    "macos":
        "macOS",

    "apple safari":
        "Safari",

    "safari":
        "Safari",

    "apple ios":
        "iOS",

    "ios":
        "iOS",


    # ========================================================
    # TESTING
    # ========================================================

    "microsoft playwright":
        "Playwright",

    "playwright":
        "Playwright",

    "rest assured":
        "REST Assured",

    "apache jmeter":
        "Apache JMeter",

    "appium":
        "Appium",

    "testng":
        "TestNG",


    # ========================================================
    # OTHER TECHNOLOGIES
    # ========================================================

    "figma":
        "Figma",

    "adobe xd":
        "Adobe XD",

    "prometheus":
        "Prometheus",

    "grafana":
        "Grafana",

    "elasticsearch":
        "Elasticsearch",

    "redis":
        "Redis",

    "snowflake":
        "Snowflake",

    "graphql":
        "GraphQL",

    "single sign-on sso":
        "Single sign-on SSO",

    "sso":
        "Single sign-on SSO",
}


# ============================================================
# NORMALIZATION FUNCTION
# ============================================================

def normalize_skill(skill):
    """
    Convert a skill name into its canonical representation.

    Examples:
        Apache Kafka -> Kafka
        IBM Terraform -> Terraform
        React.js -> React
        ReactJS -> React
        Spring Boot -> Spring Framework
        REST API -> RESTful API
    """

    if not isinstance(skill, str):
        return skill

    cleaned = skill.strip()

    if not cleaned:
        return cleaned

    return SKILL_ALIASES.get(
        cleaned.lower(),
        cleaned
    )