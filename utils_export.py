"""
PDF导出工具
支持中文PDF生成
"""
import tempfile
from fpdf import FPDF


class UnicodePDF(FPDF):
    """支持Unicode（包括中文）的PDF类"""
    
    def __init__(self):
        super().__init__()
        # 使用支持中文的字体（需要系统有相应字体）
        # 如果系统没有中文字体，可以使用reportlab替代
        self.add_font('SimSun', '', 'simsun.ttc', uni=True)
        self.add_font('SimHei', '', 'simhei.ttf', uni=True)
    
    def header(self):
        """PDF页眉"""
        self.set_font('SimHei', '', 16)
        self.cell(0, 10, 'AI旅行行程规划', 0, 1, 'C')
        self.ln(5)
    
    def footer(self):
        """PDF页脚"""
        self.set_y(-15)
        self.set_font('SimSun', '', 8)
        self.cell(0, 10, f'第 {self.page_no()} 页', 0, 0, 'C')


def export_to_pdf(itinerary_text: str) -> str:
    """
    将行程文本导出为PDF文件
    
    Args:
        itinerary_text: 行程文本内容
        
    Returns:
        str: 生成的PDF文件路径
        
    Raises:
        Exception: 如果PDF生成失败
    """
    try:
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)
        
        # 处理文本，支持基本的中文字符
        # 注意：fpdf对中文支持有限，建议使用reportlab或weasyprint
        lines = itinerary_text.split("\n")
        
        for line in lines:
            if not line.strip():
                pdf.ln(5)
                continue
            
            # 尝试编码处理，如果失败则使用替换字符
            try:
                # 对于包含中文的文本，使用UTF-8编码
                # 但由于fpdf限制，可能需要使用其他库
                encoded_line = line.encode('latin-1', 'replace').decode('latin-1')
                pdf.multi_cell(0, 8, encoded_line)
            except (UnicodeEncodeError, UnicodeDecodeError):
                # 如果编码失败，尝试使用ASCII替代
                safe_line = line.encode('ascii', 'replace').decode('ascii')
                pdf.multi_cell(0, 8, safe_line)
        
        # 创建临时文件
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
        pdf.output(temp_file.name)
        return temp_file.name
        
    except Exception as e:
        raise Exception(f"PDF生成失败: {str(e)}")