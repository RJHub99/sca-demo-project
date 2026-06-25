# Dependency-Track SCA Demo Project

## Overview

This project demonstrates **Software Composition Analysis (SCA)** using **Dependency-Track** and **CycloneDX**. A sample Python application was created, an SBOM was generated, and the project was analyzed in Dependency-Track.

## Tools Used

* Python
* Dependency-Track
* CycloneDX
* Docker
* Git
* GitHub
* Kali Linux

## Project Structure

```text
dependency-track-project/
├── app.py
├── requirements.txt
├── sbom.xml
├── .gitignore
└── README.md
```

## Dependencies

* Flask 1.0
* requests 2.19.0
* urllib3 1.23

## Steps Performed

1. Created a sample Python application.
2. Added third-party dependencies.
3. Generated an SBOM using CycloneDX.
4. Deployed Dependency-Track using Docker.
5. Created a project in Dependency-Track.
6. Uploaded the SBOM.
7. Imported and analyzed project components.

## Results

* Successfully generated an SBOM.
* Successfully imported the SBOM into Dependency-Track.
* Identified three third-party components:

  * Flask 1.0
  * requests 2.19.0
  * urllib3 1.23

**Note:** During this demonstration, no vulnerabilities were displayed after analysis. The project successfully demonstrates the end-to-end SCA workflow, including SBOM generation and dependency inventory.

## Skills Demonstrated

* Software Composition Analysis (SCA)
* Software Bill of Materials (SBOM)
* Dependency-Track
* Docker
* Open Source Dependency Management
* Git & GitHub

