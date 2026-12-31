


class MASK_DATA:
    def __init__(self):
        pass
    def mask_data(self, data):
        data['messages'] = data["messages"].replace(r'UPI:\S+', 'UPI:XXXXXXXXXXXX', regex=True)
        data['messages'] = data['messages'].str.replace('*8988', '*****', regex=False)
        data['messages'] = data['messages'].str.replace('XXXX8988', 'XXXXXXXX', regex=False)
        data['messages'] = data['messages'].str.replace(r'(IMPS Ref no\.\s*)\d+', r'\g<1>XXXXXXXXXXXX', regex=True)
        data['messages'] = data['messages'].str.replace(r'(mobile\s+)\d+', r'\g<1>XXXXXXXXXX', regex=True)
        data['messages'] = data['messages'].str.replace('SARIKONDA ABHYUDAYA', 'FIRSTNAME SECONDNAME')
        data['messages'] = data['messages'].str.replace('MATTAPALLI KISHOR', 'FIRSTNAME SECONDNAME')
        data['messages'] = data['messages'].str.replace('PITTYMUNI NIkHILESH', 'FIRSTNAME SECONDNAME')
        data['messages'] = data['messages'].str.replace('NARAMREDDY', 'FIRSTNAME')
        data['messages'] = data['messages'].str.replace('abhyudayasarikonda27@okicici', 'emailid@okicici')
        data['messages'] = data['messages'].str.replace('nikhileshchandra102@okicici', 'emailid@okicici')
        data['messages'] = data['messages'].str.replace('chandrakalaguntumadugu@ybl', 'emailid@ybl')
        data['messages'] = data['messages'].str.replace(r'((?:IMPS|UPI)\s*Ref\s*[Nn]o\.?\s*)\d+',r'\g<1>XXXXXXXXXXXX',regex=True)
        data['messages'] = data['messages'].str.replace('9289592895', 'XXXXXXXXXX', regex=True)
        data['messages'] = data['messages'].str.replace(r'(VPA\s+)(\d+)@(\w+)',r'\g<1>XXXXXXXXXX@\g<3>',regex=True)
        data['messages'] = data['messages'].str.replace('SARIKONDA AB.', 'NAME.', regex=True)
        data['messages'] = data['messages'].str.replace('MATTAPALLI K.', 'NAME.', regex=True)
        data['messages'] = data['messages'].str.replace('RUPESH KUMAR.', 'NAME.', regex=True)
        data['messages'] = data['messages'].str.replace(r'(?<=RRN )\d+', 'XXXXXXXXXXXX', regex=True)
        data['messages'] = data['messages'].str.replace('Mrs Chandrakala Guntumadugu.', 'NAME.', regex=True)
        data['messages'] = data['messages'].str.replace('SANKAR  GUNTAMADUGU.', 'NAME.', regex=True)
        data['messages'] = data['messages'].str.replace('Sarikonda Abhyudaya.', 'NAME.', regex=True)
        data['messages'] = data['messages'].str.replace('Rupesh  Kumar.', 'NAME.')
        return data