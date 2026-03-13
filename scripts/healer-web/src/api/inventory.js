export const getInventory = async () => {
  const response = await api.get('/api/v1/inventory'); // We will add this route to FastAPI next
  return response.data;
};