import os

def create_react_native_app(project_name: str):
    if not project_name:
        return "❌ project_name is required"

    base_path = os.path.join(os.getcwd(), project_name)

    if os.path.exists(base_path):
        return f"❌ Project '{project_name}' already exists."

    folders = [
        "src",
        "src/screens",
        "src/components",
        "src/navigation",
        "src/utils",
        "src/assets"
    ]

    for folder in folders:
        os.makedirs(os.path.join(base_path, folder), exist_ok=True)

    files = {
        "src/screens/HomeScreen.jsx": """\
import React from "react";
import { View, Text, StyleSheet } from "react-native";

export default function HomeScreen() {
  return (
    <View style={styles.container}>
      <Text style={styles.title}>Hello from React Native</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, justifyContent: "center", alignItems: "center" },
  title: { fontSize: 24, fontWeight: "bold" },
});
""",
        "src/navigation/AppNavigator.jsx": """\
import React from "react";
import { NavigationContainer } from "@react-navigation/native";
import { createNativeStackNavigator } from "@react-navigation/native-stack";
import HomeScreen from "../screens/HomeScreen";

const Stack = createNativeStackNavigator();

export default function AppNavigator() {
  return (
    <NavigationContainer>
      <Stack.Navigator>
        <Stack.Screen name="Home" component={HomeScreen} />
      </Stack.Navigator>
    </NavigationContainer>
  );
}
""",
        "src/utils/helpers.js": "// Utility functions\n",
        "src/components/.gitkeep": "",
        "src/assets/.gitkeep": "",
        "App.jsx": """\
import React from "react";
import AppNavigator from "./src/navigation/AppNavigator";

export default function App() {
  return <AppNavigator />;
}
""",
        "package.json": f"""\
{{
  "name": "{project_name}",
  "version": "1.0.0",
  "main": "App.jsx",
  "scripts": {{
    "start": "expo start",
    "android": "expo start --android",
    "ios": "expo start --ios"
  }},
  "dependencies": {{
    "expo": "~50.0.0",
    "react": "18.2.0",
    "react-native": "0.73.0",
    "@react-navigation/native": "^6.0.0",
    "@react-navigation/native-stack": "^6.0.0",
    "react-native-screens": "*",
    "react-native-safe-area-context": "*"
  }}
}}
""",
        ".gitignore": "node_modules\n.expo\n.env\n",
        ".env.example": "API_URL=http://localhost:8000\n",
        "README.md": f"# {project_name}\n\nReact Native app boilerplate\n"
    }

    for file_path, content in files.items():
        full_path = os.path.join(base_path, file_path)
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(content)

    return f"✅ React Native app boilerplate '{project_name}' created successfully at {base_path}"