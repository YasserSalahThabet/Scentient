import React, { useState } from 'react';
import { View, Text, StyleSheet, TouchableOpacity, SafeAreaView, ScrollView, ActivityIndicator, Alert } from 'react-native';
import { colors, typography, spacing } from '../../theme';
import { useQuizStore, ScentTradition } from '../../store/quizStore';
import { submitQuiz } from '../../api/quizApi';

interface Option {
  label: string;
  value: string;
}

interface Question {
  id: string;
  question: string;
  type: 'scale' | 'choice' | 'multi-choice';
  options?: Option[];
  labels?: string[];
  section: string;
}

const QUESTIONS: Question[] = [
  // Section: Tradition
  {
    id: 'tradition_preference',
    question: 'Which scent tradition speaks to your soul?',
    type: 'choice',
    section: 'Tradition',
    options: [
      { label: 'Western (Fresh, Floral, Airy)', value: 'Western' },
      { label: 'Eastern (Rich, Spicy, Intense)', value: 'Eastern' },
      { label: 'Both (A personalized dual-blend)', value: 'Both' },
      { label: 'No Preference', value: 'No Preference' },
    ],
  },
  // Section: Big Five
  {
    id: 'openness',
    question: 'I enjoy exploring new ideas and experiences.',
    type: 'scale',
    section: 'Personality',
    labels: ['Prefer routine', 'Love novelty'],
  },
  {
    id: 'conscientiousness',
    question: 'I like to have a plan and follow it.',
    type: 'scale',
    section: 'Personality',
    labels: ['Go with the flow', 'Meticulously planned'],
  },
  {
    id: 'extraversion',
    question: 'I feel energized by social gatherings.',
    type: 'scale',
    section: 'Personality',
    labels: ['Prefer solitude', 'Thrive in crowds'],
  },
  {
    id: 'agreeableness',
    question: 'I value harmony and try to avoid conflict.',
    type: 'scale',
    section: 'Personality',
    labels: ['Speak my mind', 'Keep the peace'],
  },
  {
    id: 'neuroticism',
    question: 'I tend to worry about things.',
    type: 'scale',
    section: 'Personality',
    labels: ['Easy-going', 'Deeply sensitive'],
  },
  // Section: Mood
  {
    id: 'current_mood',
    question: 'How are you feeling today?',
    type: 'choice',
    section: 'Mood',
    options: [
      'Happy', 'Relaxed', 'Energetic', 'Romantic', 'Focused', 'Calm',
      'Confident', 'Playful', 'Adventurous', 'Mysterious', 'Sensual', 'Nostalgic'
    ].map(m => ({ label: m, value: m })),
  },
  // Section: Scent Preferences
  {
    id: 'liked_scent_families',
    question: 'Which scent families do you love?',
    type: 'multi-choice',
    section: 'Preferences',
    options: [
      'citrus', 'fruity', 'floral', 'green', 'herbal', 'spicy',
      'woody', 'musky', 'amber', 'oriental', 'gourmand', 'aquatic', 'earthy'
    ].map(s => ({ label: s.charAt(0).toUpperCase() + s.slice(1), value: s })),
  },
  {
    id: 'intensity_preference',
    question: 'How strong do you like your fragrance?',
    type: 'choice',
    section: 'Preferences',
    options: [
      { label: 'Light', value: 'Light' },
      { label: 'Moderate', value: 'Moderate' },
      { label: 'Strong', value: 'Strong' },
      { label: 'Intense', value: 'Intense' },
    ],
  },
  // Section: Lifestyle
  {
    id: 'age_group',
    question: "What's your age group?",
    type: 'choice',
    section: 'Lifestyle',
    options: [
      { label: '18-24', value: '18-24' },
      { label: '25-34', value: '25-34' },
      { label: '35-44', value: '35-44' },
      { label: '45+', value: '45+' },
    ],
  },
  {
    id: 'primary_occasion',
    question: "What's your primary use for this fragrance?",
    type: 'choice',
    section: 'Lifestyle',
    options: [
      'Everyday', 'Work', 'Date Night', 'Evening Out', 'Special Event',
      'Sports/Fitness', 'Travel', 'Relaxation'
    ].map(o => ({ label: o, value: o })),
  },
  {
    id: 'season',
    question: "What season will you wear this in?",
    type: 'choice',
    section: 'Lifestyle',
    options: ['Spring', 'Summer', 'Autumn', 'Winter', 'All Season'].map(s => ({ label: s, value: s })),
  },
  {
    id: 'fragrance_experience',
    question: "How experienced are you with fragrances?",
    type: 'choice',
    section: 'Lifestyle',
    options: [
      { label: 'Beginner', value: 'Beginner' },
      { label: 'Intermediate', value: 'Intermediate' },
      { label: 'Expert', value: 'Expert' },
    ],
  },
];

export const QuizScreen = ({ navigation }: any) => {
  const [currentStep, setCurrentStep] = useState(0);
  const [selectedMulti, setSelectedMulti] = useState<string[]>([]);
  const [loading, setLoading] = useState(false);
  
  const setAnswer = useQuizStore((state) => state.setAnswer);
  const setTradition = useQuizStore((state) => state.setTradition);
  const answers = useQuizStore((state) => state.answers);

  const currentQuestion = QUESTIONS[currentStep];

  const handleNext = async (value: any) => {
    const q = QUESTIONS[currentStep];
    
    if (q.id === 'tradition_preference') {
      const tradMap: Record<string, ScentTradition> = {
        'Western': 'western',
        'Eastern': 'eastern',
        'Both': 'fusion',
        'No Preference': 'fusion'
      };
      setTradition(tradMap[value] || 'western');
    }

    setAnswer(q.id, value);

    if (currentStep < QUESTIONS.length - 1) {
      setCurrentStep(currentStep + 1);
      setSelectedMulti([]);
    } else {
      await submitAllResults();
    }
  };

  const submitAllResults = async () => {
    setLoading(true);
    try {
      // Map flat answers to nested backend schema
      const payload = {
        big_five: {
          openness: answers.openness,
          conscientiousness: answers.conscientiousness,
          extraversion: answers.extraversion,
          agreeableness: answers.agreeableness,
          neuroticism: answers.neuroticism,
        },
        current_mood: answers.current_mood,
        scent_preferences: {
          liked_scent_families: answers.liked_scent_families || [],
          disliked_scent_families: [], // We can add this question later
          intensity_preference: answers.intensity_preference,
          tradition_preference: answers.tradition_preference,
        },
        lifestyle: {
          age_group: answers.age_group,
          primary_occasion: answers.primary_occasion,
          season: answers.season,
          fragrance_experience: answers.fragrance_experience,
        }
      };

      const result = await submitQuiz(payload);
      // Store result in dashboard params or a separate store if needed
      navigation.navigate('Main', { screen: 'Home', params: { result } });
    } catch (error: any) {
      Alert.alert('Submission Failed', error.message || 'Could not connect to backend');
    } finally {
      setLoading(false);
    }
  };

  const toggleMulti = (val: string) => {
    if (selectedMulti.includes(val)) {
      setSelectedMulti(selectedMulti.filter(v => v !== val));
    } else {
      setSelectedMulti([...selectedMulti, val]);
    }
  };

  const renderQuestion = () => {
    if (currentQuestion.type === 'scale') {
      return (
        <View style={styles.scaleContainer}>
          <Text style={styles.questionText}>{currentQuestion.question}</Text>
          <View style={styles.scaleOptions}>
            {[1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map((val) => (
              <TouchableOpacity
                key={val}
                style={[
                  styles.scaleButton,
                  answers[currentQuestion.id] === val && styles.selectedOption,
                ]}
                onPress={() => handleNext(val)}
              >
                <Text style={[
                  styles.scaleText,
                  answers[currentQuestion.id] === val && styles.selectedOptionText,
                ]}>{val}</Text>
              </TouchableOpacity>
            ))}
          </View>
          <View style={styles.scaleLabels}>
            <Text style={styles.label}>{currentQuestion.labels?.[0]}</Text>
            <Text style={styles.label}>{currentQuestion.labels?.[1]}</Text>
          </View>
        </View>
      );
    }

    if (currentQuestion.type === 'multi-choice') {
      return (
        <View>
          <Text style={styles.questionText}>{currentQuestion.question}</Text>
          <View style={styles.multiGrid}>
            {currentQuestion.options?.map((opt) => (
              <TouchableOpacity
                key={opt.value}
                style={[
                  styles.multiOption,
                  selectedMulti.includes(opt.value) && styles.selectedOption
                ]}
                onPress={() => toggleMulti(opt.value)}
              >
                <Text style={[
                  styles.multiText,
                  selectedMulti.includes(opt.value) && styles.selectedOptionText
                ]}>{opt.label}</Text>
              </TouchableOpacity>
            ))}
          </View>
          <TouchableOpacity 
            style={styles.nextButton}
            onPress={() => handleNext(selectedMulti)}
            disabled={selectedMulti.length === 0}
          >
            <Text style={styles.nextButtonText}>Continue</Text>
          </TouchableOpacity>
        </View>
      );
    }

    return (
      <View>
        <Text style={styles.questionText}>{currentQuestion.question}</Text>
        <ScrollView style={styles.optionsList}>
          {currentQuestion.options?.map((opt) => (
            <TouchableOpacity
              key={opt.value}
              style={styles.optionButton}
              onPress={() => handleNext(opt.value)}
            >
              <Text style={styles.optionText}>{opt.label}</Text>
            </TouchableOpacity>
          ))}
        </ScrollView>
      </View>
    );
  };

  if (loading) {
    return (
      <View style={styles.centered}>
        <ActivityIndicator size="large" color={colors.secondary} />
        <Text style={styles.loadingText}>Analyzing your profile...</Text>
      </View>
    );
  }

  return (
    <SafeAreaView style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.sectionTitle}>{currentQuestion.section}</Text>
        <View style={styles.progressBar}>
          <View 
            style={[
              styles.progressFill, 
              { width: `${((currentStep + 1) / QUESTIONS.length) * 100}%` }
            ]} 
          />
        </View>
      </View>
      <View style={styles.content}>
        {renderQuestion()}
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
  },
  header: {
    padding: spacing.lg,
  },
  sectionTitle: {
    ...typography.caption,
    color: colors.secondary,
    textTransform: 'uppercase',
    letterSpacing: 2,
    marginBottom: spacing.sm,
  },
  progressBar: {
    height: 4,
    backgroundColor: 'rgba(245, 240, 235, 0.1)',
    borderRadius: 2,
  },
  progressFill: {
    height: '100%',
    backgroundColor: colors.secondary,
    borderRadius: 2,
  },
  content: {
    flex: 1,
    padding: spacing.xl,
    justifyContent: 'center',
  },
  questionText: {
    ...typography.h2,
    color: colors.text,
    textAlign: 'center',
    marginBottom: spacing.xl,
  },
  optionsList: {
    maxHeight: 400,
  },
  optionButton: {
    backgroundColor: 'rgba(245, 240, 235, 0.05)',
    borderWidth: 1,
    borderColor: 'rgba(245, 240, 235, 0.1)',
    padding: spacing.lg,
    borderRadius: 12,
    marginBottom: spacing.md,
  },
  optionText: {
    ...typography.body,
    color: colors.text,
    textAlign: 'center',
  },
  scaleContainer: {
    alignItems: 'center',
  },
  scaleOptions: {
    flexDirection: 'row',
    flexWrap: 'wrap',
    justifyContent: 'center',
    width: '100%',
    marginBottom: spacing.md,
  },
  scaleButton: {
    width: 40,
    height: 40,
    borderRadius: 20,
    borderWidth: 1,
    borderColor: 'rgba(245, 240, 235, 0.2)',
    justifyContent: 'center',
    alignItems: 'center',
    margin: 4,
  },
  scaleText: {
    fontSize: 14,
    fontWeight: '600',
    color: colors.text,
  },
  scaleLabels: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    width: '100%',
    paddingHorizontal: spacing.md,
  },
  label: {
    ...typography.caption,
    color: colors.textSecondary,
    maxWidth: '40%',
    textAlign: 'center',
  },
  multiGrid: {
    flexDirection: 'row',
    flexWrap: 'wrap',
    justifyContent: 'center',
    marginBottom: spacing.xl,
  },
  multiOption: {
    paddingHorizontal: spacing.md,
    paddingVertical: spacing.sm,
    borderRadius: 20,
    borderWidth: 1,
    borderColor: 'rgba(245, 240, 235, 0.2)',
    margin: 4,
  },
  multiText: {
    ...typography.caption,
    color: colors.text,
  },
  nextButton: {
    backgroundColor: colors.secondary,
    padding: spacing.md,
    borderRadius: 12,
    alignItems: 'center',
  },
  nextButtonText: {
    ...typography.button,
    color: colors.background,
  },
  selectedOption: {
    backgroundColor: colors.secondary,
    borderColor: colors.secondary,
  },
  selectedOptionText: {
    color: colors.background,
  },
});
