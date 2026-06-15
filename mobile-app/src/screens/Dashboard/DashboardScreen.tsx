import React, { useEffect, useState } from 'react';
import { View, Text, StyleSheet, SafeAreaView, TouchableOpacity, ScrollView, Dimensions } from 'react-native';
import { colors, typography, spacing } from '../../theme';
import { useQuizStore } from '../../store/quizStore';

const { width } = Dimensions.get('window');

export const DashboardScreen = ({ route, navigation }: any) => {
  const result = route.params?.result;
  const tradition = useQuizStore((state) => state.tradition);
  const resetQuiz = useQuizStore((state) => state.resetQuiz);
  const [blends, setBlends] = useState<any[]>([]);

  useEffect(() => {
    if (result) {
      const processedBlends = [];
      if (result.dual_blend) {
        processedBlends.push({
          ...result.dual_blend.western_blend,
          color: colors.western,
          visuals: result.dual_blend.western_blend.top_notes.notes.map((n: any) => n.name),
        });
        processedBlends.push({
          ...result.dual_blend.eastern_blend,
          color: colors.eastern,
          visuals: result.dual_blend.eastern_blend.top_notes.notes.map((n: any) => n.name),
        });
      } else if (result.blend) {
        processedBlends.push({
          ...result.blend,
          color: result.blend.tradition === 'eastern' ? colors.eastern : colors.western,
          visuals: result.blend.top_notes.notes.map((n: any) => n.name),
        });
      }
      setBlends(processedBlends);
    }
  }, [result]);

  const handleRetake = () => {
    resetQuiz();
    navigation.navigate('Onboarding');
  };

  if (!result) {
    return (
      <View style={styles.centered}>
        <Text style={styles.loadingText}>No blend data found. Please take the quiz.</Text>
        <TouchableOpacity onPress={handleRetake} style={styles.retakeButton}>
          <Text style={styles.retakeButtonText}>Go to Onboarding</Text>
        </TouchableOpacity>
      </View>
    );
  }

  const renderNoteRow = (label: string, notes: any) => {
    const noteNames = notes?.notes?.map((n: any) => n.name).join(', ') || 'None';
    return (
      <View style={styles.pyramidItem}>
        <Text style={styles.pyramidLabel}>{label}</Text>
        <Text style={styles.pyramidValue}>{noteNames}</Text>
      </View>
    );
  };

  return (
    <SafeAreaView style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.title}>Your Signature Blends</Text>
        <Text style={styles.subtitle}>
          {result.dual_blend ? 'Fusion Profile: Best of both worlds' : `${blends[0]?.tradition} Tradition`}
        </Text>
      </View>

      <ScrollView 
        horizontal 
        pagingEnabled 
        showsHorizontalScrollIndicator={false}
        contentContainerStyle={styles.scrollContent}
      >
        {blends.map((blend, index) => (
          <View key={index} style={styles.cardContainer}>
            <View style={[styles.card, { borderColor: blend.color }]}>
              <View style={[styles.tag, { backgroundColor: blend.color }]}>
                <Text style={styles.tagText}>{blend.tradition}</Text>
              </View>
              
              <View style={styles.cardContent}>
                <Text style={styles.blendName}>{blend.name}</Text>
                
                <View style={styles.visualsRow}>
                  {blend.visuals?.map((v: string) => (
                    <View key={v} style={styles.visualTag}>
                      <Text style={[styles.visualText, { color: blend.color }]}>{v}</Text>
                    </View>
                  ))}
                </View>

                <View style={styles.formulaContainer}>
                  <Text style={styles.formulaHeader}>Scent Pyramid</Text>
                  {renderNoteRow('Top', blend.top_notes)}
                  {renderNoteRow('Heart', blend.heart_notes)}
                  {renderNoteRow('Base', blend.base_notes)}
                </View>

                <Text style={styles.description}>{blend.description}</Text>
                
                <TouchableOpacity style={[styles.mixButton, { backgroundColor: blend.color }]}>
                  <Text style={styles.mixButtonText}>Mix this Blend</Text>
                </TouchableOpacity>
              </View>
            </View>
          </View>
        ))}
      </ScrollView>

      <View style={styles.footer}>
        <View style={styles.paginationDots}>
          {blends.map((_, i) => (
            <View key={i} style={[styles.dot, i === 0 ? styles.activeDot : null]} />
          ))}
        </View>
        <TouchableOpacity onPress={handleRetake} style={styles.retakeButton}>
          <Text style={styles.retakeButtonText}>Retake Quiz</Text>
        </TouchableOpacity>
      </View>
    </SafeAreaView>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: colors.background,
  },
  centered: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    backgroundColor: colors.background,
  },
  loadingText: {
    marginTop: spacing.md,
    ...typography.body,
    color: colors.textSecondary,
    textAlign: 'center',
    paddingHorizontal: spacing.xl,
  },
  header: {
    padding: spacing.xl,
    alignItems: 'center',
  },
  title: {
    ...typography.h1,
    color: colors.text,
    textAlign: 'center',
    marginBottom: spacing.xs,
  },
  subtitle: {
    ...typography.caption,
    color: colors.secondary,
    textTransform: 'uppercase',
    letterSpacing: 2,
  },
  scrollContent: {
    paddingVertical: spacing.md,
  },
  cardContainer: {
    width: width,
    paddingHorizontal: spacing.xl,
  },
  card: {
    flex: 1,
    backgroundColor: 'rgba(255, 255, 255, 0.03)',
    borderWidth: 1,
    borderRadius: 24,
    overflow: 'hidden',
    position: 'relative',
  },
  tag: {
    position: 'absolute',
    top: 0,
    right: 0,
    paddingHorizontal: spacing.lg,
    paddingVertical: spacing.sm,
    borderBottomLeftRadius: 16,
  },
  tagText: {
    ...typography.caption,
    color: colors.background,
    fontWeight: '800',
    textTransform: 'uppercase',
  },
  cardContent: {
    flex: 1,
    padding: spacing.xl,
    paddingTop: spacing.xxl * 1.5,
  },
  blendName: {
    ...typography.h1,
    color: colors.text,
    fontSize: 28,
    marginBottom: spacing.md,
  },
  visualsRow: {
    flexDirection: 'row',
    flexWrap: 'wrap',
    marginBottom: spacing.xl,
  },
  visualTag: {
    backgroundColor: 'rgba(255, 255, 255, 0.05)',
    paddingHorizontal: spacing.md,
    paddingVertical: spacing.xs,
    borderRadius: 8,
    marginRight: spacing.sm,
    marginBottom: spacing.sm,
  },
  visualText: {
    ...typography.caption,
    fontWeight: '600',
  },
  formulaContainer: {
    marginBottom: spacing.xl,
  },
  formulaHeader: {
    ...typography.caption,
    color: colors.textSecondary,
    marginBottom: spacing.md,
    textTransform: 'uppercase',
  },
  pyramidItem: {
    flexDirection: 'row',
    marginBottom: spacing.sm,
    alignItems: 'center',
  },
  pyramidLabel: {
    width: 60,
    ...typography.caption,
    color: colors.secondary,
    fontWeight: '700',
  },
  pyramidValue: {
    flex: 1,
    ...typography.body,
    color: colors.text,
  },
  description: {
    ...typography.body,
    color: colors.textSecondary,
    fontStyle: 'italic',
    lineHeight: 24,
    marginBottom: spacing.xl,
  },
  mixButton: {
    height: 56,
    borderRadius: 12,
    alignItems: 'center',
    justifyContent: 'center',
    marginTop: 'auto',
  },
  mixButtonText: {
    ...typography.button,
    color: colors.background,
  },
  footer: {
    padding: spacing.xl,
    alignItems: 'center',
  },
  paginationDots: {
    flexDirection: 'row',
    marginBottom: spacing.lg,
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
  retakeButton: {
    padding: spacing.md,
  },
  retakeButtonText: {
    color: colors.textSecondary,
    textDecorationLine: 'underline',
  },
});
