import pathlib
from dataclasses import dataclass

@dataclass
class Config:
    pasta_monitorada: pathlib.Path = pathlib.Path(r"C:\EntradaDocEx")
    planilha_saida: pathlib.Path   = pathlib.Path(r"output\DocEx_Resultado.xlsx")
    log_level: str = "INFO"
    usar_llm_se_regex_falhar: bool = True
    model_llm: str = "gpt-4o-mini"
    cache_llm: bool = True