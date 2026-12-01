class AscSort:
    def apply(self, array):
        temp = array.ravel()
        temp.sort(descending=False)
        return temp.reshape(array.shape)

class DescSort:
    def apply(self, array):
        temp = array.ravel()
        temp.sort(descending=True)
        return temp.reshape(array.shape)

class ElemDbl:
    def apply(self, array):
        return array*2