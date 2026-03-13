import api from './axios';

export const getDisruptionAnalysis = async (cost, logistics) => {
  const response = await api.post('/api/v1/disruptions/analyze', {
    new_vendor_cost: cost,
    logistics_choice: logistics
  });
  return response.data;
};