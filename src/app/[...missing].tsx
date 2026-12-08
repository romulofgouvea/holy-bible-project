import { Redirect } from "expo-router";
import { ROUTES } from "../constants/routes";

export default function MissingScreen() {
  return <Redirect href={ROUTES.BIBLE as any} />;
}
