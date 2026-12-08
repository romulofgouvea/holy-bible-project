import { useEffect, useState } from "react";

export function useNavigationHistory() {
  const [canGoBack, setCanGoBack] = useState(false);

  useEffect(() => {
    // Logic for navigation history
  }, []);

  return {
    canGoBack,
    setCanGoBack,
  };
}
