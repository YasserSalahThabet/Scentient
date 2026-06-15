export const colors = {
  primary: '#2D1B3D', // Amethyst
  secondary: '#C88A5B', // Amber
  background: '#1A1D2B', // Navy (Dark mode default)
  surface: '#2D1B3D',
  text: '#F5F0EB', // Cream
  textSecondary: 'rgba(245, 240, 235, 0.6)',
  accent: '#E8B4A2', // Rose Gold
  error: '#D94A5F',
  success: '#4CAF7A',
  warning: '#E8A838',
  info: '#6B8DD4',
  
  // Specific tradition colors
  western: '#6B8DD4', // Cool blue
  eastern: '#C88A5B', // Warm amber
};

export const spacing = {
  xs: 4,
  sm: 8,
  md: 16,
  lg: 24,
  xl: 32,
  xxl: 48,
};

export const typography = {
  h1: {
    fontSize: 32,
    fontWeight: '700' as const,
    fontFamily: 'System', // Use Sora if available
  },
  h2: {
    fontSize: 24,
    fontWeight: '600' as const,
    fontFamily: 'System', // Use Sora if available
  },
  h3: {
    fontSize: 20,
    fontWeight: '600' as const,
  },
  body: {
    fontSize: 16,
    fontWeight: '400' as const,
    fontFamily: 'System', // Use Inter if available
  },
  caption: {
    fontSize: 12,
    fontWeight: '400' as const,
    fontFamily: 'System',
  },
  button: {
    fontSize: 16,
    fontWeight: '600' as const,
  }
};
