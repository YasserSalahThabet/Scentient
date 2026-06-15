import React, { useEffect, useState } from 'react';
import { View, Text, StyleSheet, SafeAreaView, FlatList, TouchableOpacity, ActivityIndicator, Alert } from 'react-native';
import { colors, typography, spacing } from '../../theme';
import { listBlends } from '../../api/blendApi';
import { listQuizResponses } from '../../api/quizApi';

export const HistoryScreen = ({ navigation }: any) => {
  const [data, setData] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [viewMode, setViewMode] = useState<'blends' | 'quizzes'>('blends');

  useEffect(() => {
    fetchData();
  }, [viewMode]);

  const fetchData = async () => {
    setLoading(true);
    try {
      if (viewMode === 'blends') {
        const blends = await listBlends();
        setData(blends);
      } else {
        const quizzes = await listQuizResponses();
        setData(quizzes);
      }
    } catch (error: any) {
      Alert.alert('Error', `Failed to fetch ${viewMode} history`);
    } finally {
      setLoading(false);
    }
  };

  const renderBlendItem = (item: any) => (
    <TouchableOpacity 
      style={[styles.blendCard, { borderColor: item.tradition === 'eastern' ? colors.eastern : colors.western }]}
      onPress={() => navigation.navigate('Home', { result: { blend: item } })}
    >
      <View style={styles.cardHeader}>
        <Text style={styles.blendName}>{item.name}</Text>
        <Text style={[styles.traditionTag, { color: item.tradition === 'eastern' ? colors.eastern : colors.western }]}>
          {item.tradition.toUpperCase()}
        </Text>
      </View>
      <Text style={styles.date}>{new Date(item.created_at).toLocaleDateString()}</Text>
      <Text style={styles.notes} numberOfLines={1}>
        {item.top_notes.notes.map((n: any) => n.name).join(', ')}
      </Text>
    </TouchableOpacity>
  );

  const renderQuizItem = (item: any) => (
    <TouchableOpacity 
      style={styles.quizCard}
      onPress={() => navigation.navigate('Home', { quizId: item.id })}
    >
      <View style={styles.cardHeader}>
        <Text style={styles.blendName}>{item.personality_label || 'Unnamed Profile'}</Text>
        <Text style={styles.moodTag}>{item.current_mood}</Text>
      </View>
      <Text style={styles.date}>{new Date(item.created_at).toLocaleDateString()}</Text>
    </TouchableOpacity>
  );

  if (loading && data.length === 0) {
    return (
      <View style={styles.centered}>
        <ActivityIndicator size="large" color={colors.secondary} />
      </View>
    );
  }

  return (
    <SafeAreaView style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.title}>History</Text>
        <View style={styles.toggleContainer}>
          <TouchableOpacity 
            style={[styles.toggleButton, viewMode === 'blends' && styles.activeToggle]}
            onPress={() => setViewMode('blends')}
          >
            <Text style={[styles.toggleText, viewMode === 'blends' && styles.activeToggleText]}>Blends</Text>
          </TouchableOpacity>
          <TouchableOpacity 
            style={[styles.toggleButton, viewMode === 'quizzes' && styles.activeToggle]}
            onPress={() => setViewMode('quizzes')}
          >
            <Text style={[styles.toggleText, viewMode === 'quizzes' && styles.activeToggleText]}>Quizzes</Text>
          </TouchableOpacity>
        </View>
      </View>
      <FlatList
        data={data}
        renderItem={({ item }) => viewMode === 'blends' ? renderBlendItem(item) : renderQuizItem(item)}
        keyExtractor={(item) => item.id}
        contentContainerStyle={styles.listContent}
        ListEmptyComponent={
          <View style={styles.emptyContainer}>
            <Text style={styles.emptyText}>No {viewMode} found.</Text>
            <TouchableOpacity style={styles.quizButton} onPress={() => navigation.navigate('Quiz')}>
              <Text style={styles.quizButtonText}>Take the Quiz</Text>
            </TouchableOpacity>
          </View>
        }
        onRefresh={fetchData}
        refreshing={loading}
      />
    </SafeAreaView>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: colors.background,
  },
  header: {
    padding: spacing.xl,
    borderBottomWidth: 1,
    borderBottomColor: 'rgba(255,255,255,0.05)',
  },
  title: {
    ...typography.h1,
    color: colors.text,
    marginBottom: spacing.lg,
  },
  toggleContainer: {
    flexDirection: 'row',
    backgroundColor: 'rgba(255,255,255,0.05)',
    borderRadius: 8,
    padding: 4,
  },
  toggleButton: {
    flex: 1,
    paddingVertical: 8,
    alignItems: 'center',
    borderRadius: 6,
  },
  activeToggle: {
    backgroundColor: colors.secondary,
  },
  toggleText: {
    ...typography.caption,
    color: colors.textSecondary,
    fontWeight: '600',
  },
  activeToggleText: {
    color: colors.background,
  },
  listContent: {
    padding: spacing.xl,
  },
  blendCard: {
    backgroundColor: 'rgba(255, 255, 255, 0.03)',
    borderRadius: 16,
    padding: spacing.lg,
    marginBottom: spacing.md,
    borderLeftWidth: 4,
  },
  quizCard: {
    backgroundColor: 'rgba(255, 255, 255, 0.03)',
    borderRadius: 16,
    padding: spacing.lg,
    marginBottom: spacing.md,
    borderWidth: 1,
    borderColor: 'rgba(255,255,255,0.05)',
  },
  cardHeader: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: spacing.xs,
  },
  blendName: {
    ...typography.h3,
    color: colors.text,
    flex: 1,
  },
  traditionTag: {
    ...typography.caption,
    fontWeight: '700',
  },
  moodTag: {
    ...typography.caption,
    color: colors.accent,
    fontWeight: '600',
  },
  date: {
    ...typography.caption,
    color: colors.textSecondary,
    marginBottom: spacing.sm,
  },
  notes: {
    ...typography.body,
    color: colors.textSecondary,
    fontSize: 14,
  },
  centered: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    backgroundColor: colors.background,
  },
  emptyContainer: {
    alignItems: 'center',
    marginTop: 100,
  },
  emptyText: {
    ...typography.body,
    color: colors.textSecondary,
    marginBottom: spacing.xl,
  },
  quizButton: {
    backgroundColor: colors.secondary,
    paddingHorizontal: spacing.xl,
    paddingVertical: spacing.md,
    borderRadius: 12,
  },
  quizButtonText: {
    ...typography.button,
    color: colors.background,
  },
});
