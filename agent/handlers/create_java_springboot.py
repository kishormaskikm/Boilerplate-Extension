import os

def create_java_springboot(project_name: str):
    if not project_name:
        return "❌ project_name is required"

    base_path = os.path.join(os.getcwd(), project_name)

    if os.path.exists(base_path):
        return f"❌ Project '{project_name}' already exists."

    # Java package convention: com.example.projectname
    safe_name = project_name.lower().replace("-", "").replace("_", "")
    package_path = f"src/main/java/com/example/{safe_name}"
    resources_path = "src/main/resources"
    test_path = f"src/test/java/com/example/{safe_name}"

    folders = [
        package_path,
        f"{package_path}/controller",
        f"{package_path}/service",
        f"{package_path}/repository",
        f"{package_path}/model",
        f"{package_path}/dto",
        f"{package_path}/config",
        resources_path,
        test_path
    ]

    for folder in folders:
        os.makedirs(os.path.join(base_path, folder), exist_ok=True)

    files = {
        f"{package_path}/Application.java": f"""\
package com.example.{safe_name};

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class Application {{

    public static void main(String[] args) {{
        SpringApplication.run(Application.class, args);
    }}
}}
""",
        f"{package_path}/controller/HealthController.java": f"""\
package com.example.{safe_name}.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.Map;

@RestController
@RequestMapping("/api")
public class HealthController {{

    @GetMapping("/health")
    public ResponseEntity<Map<String, String>> health() {{
        return ResponseEntity.ok(Map.of("status", "ok"));
    }}
}}
""",
        f"{package_path}/config/AppConfig.java": f"""\
package com.example.{safe_name}.config;

import org.springframework.context.annotation.Configuration;

@Configuration
public class AppConfig {{
    // Add your beans and configuration here
}}
""",
        f"{resources_path}/application.properties": f"""\
spring.application.name={project_name}
server.port=8080
""",
        f"{test_path}/ApplicationTest.java": f"""\
package com.example.{safe_name};

import org.junit.jupiter.api.Test;
import org.springframework.boot.test.context.SpringBootTest;

@SpringBootTest
class ApplicationTest {{

    @Test
    void contextLoads() {{
    }}
}}
""",
        "pom.xml": f"""\
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
         xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 
         http://maven.apache.org/xsd/maven-4.0.0.xsd">

    <modelVersion>4.0.0</modelVersion>

    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>3.2.0</version>
        <relativePath/>
    </parent>

    <groupId>com.example</groupId>
    <artifactId>{project_name}</artifactId>
    <version>0.0.1-SNAPSHOT</version>
    <name>{project_name}</name>
    <description>Spring Boot boilerplate</description>

    <properties>
        <java.version>17</java.version>
    </properties>

    <dependencies>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-web</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-data-jpa</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-validation</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-devtools</artifactId>
            <scope>runtime</scope>
            <optional>true</optional>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-test</artifactId>
            <scope>test</scope>
        </dependency>
    </dependencies>

    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
            </plugin>
        </plugins>
    </build>

</project>
""",
        ".gitignore": "target/\n*.class\n*.jar\n.env\n.idea/\n*.iml\n",
        "README.md": f"# {project_name}\n\nSpring Boot backend boilerplate\n"
    }

    for file_path, content in files.items():
        full_path = os.path.join(base_path, file_path)
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(content)

    return f"✅ Java Spring Boot boilerplate '{project_name}' created successfully at {base_path}"