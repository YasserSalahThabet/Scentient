import React, { useState } from 'react';
import { View, Text, StyleSheet, TouchableOpacity, SafeAreaView, Dimensions, ScrollView } from 'react-native';
import { colors, typography, spacing } from '../../theme';

const { width } = Dimensions.get('window');

const SLIDES = [
  {
    title: 'Your Scent, Decoded',
    description: 'Our AI analyzes your personality to find your perfect notes.',
    icon: '✨',
  },
  {
    title: 'Two Traditions, One You',
    description: 'Explore light Western Florals or deep Eastern Ouds, or a fusion of both.',
    icon: '🌍',
  },
  {
    title: 'Mixed Fresh, Every Time',
    description: 'Connect to your Scentient Studio and watch your blend come to life.',
    icon: '🧪',
  }
];

export const OnboardingScreen = ({ navigation }: any) => {
  const [activeSlide, setActiveSlide] = useState(0);

  return (
    <SafeAreaView style={styles.container}>
      <View style={styles.carousel}>
        <Text style={styles.icon}>{SLIDES[activeSlide].icon}</Text>
        <Text style={styles.title}>{SLIDES[activeSlide].title}</Text>
        <Text style={styles.description}>{SLIDES[activeSlide].description}</Text>
        
        <View style={styles.pagination}>
          {SLIDES.map((_, i) => (
            <View 
              key={i} 
              style={[
                styles.dot, 
                i === activeSlide && styles.activeDot
              ]} 
            />
          ))}
        </View>
      </View>

      <View style={styles.footer}>
        {activeSlide < SLIDES.length - 1 ? (
          <TouchableOpacity 
            style={styles.button}
            onPress={() => setActiveSlide(activeSlide + 1)}
          >
            <Text style={styles.buttonText}>Next</Text>
          </TouchableOpacity>
        ) : (
          <TouchableOpacity 
            style={styles.button}
            onPress={() => navigation.navigate('Login')}
          >
            <Text style={styles.buttonText}>Begin Your Journey</Text>
          </TouchableOpacity>
        )}
      </View>
    </SafeAreaView>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: colors.background,
  },
  carousel: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    padding: spacing.xl,
  },
  icon: {
    fontSize: 80,
    marginBottom: spacing.xxl,
  },
  title: {
    ...typography.h1,
    color: colors.text,
    textAlign: 'center',
    marginBottom: spacing.md,
  },
  description: {
    ...typography.body,
    color: colors.textSecondary,
    textAlign: 'center',
    paddingHorizontal: spacing.xl,
  },
  pagination: {
    flexDirection: 'row',
    marginTop: spacing.xxl,
  },
  dot: {
    width: 8,
    height: 8,
    borderRadius: 4,
    backgroundColor: 'rgba(245, 240, 235, 0.2)',
    marginHorizontal: 4,
  },
  activeDot: {
    backgroundColor: colors.secondary,
    width: 20,
  },
  footer: {
    padding: spacing.xl,
  },
  button: {
    backgroundColor: colors.secondary,
    height: 56,
    borderRadius: 12,
    justifyContent: 'center',
    alignItems: 'center',
  },
  buttonText: {
    ...typography.button,
    color: colors.background,
  },
});
