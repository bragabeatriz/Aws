def descrever_servico(servico):
    servicos = {
        "Amazon S3 Versioning": "Controle de versões de objetos no S3",
        "Amazon CloudFront": "CDN para entrega rápida de conteúdo",
        "Amazon Glacier": "Arquivamento de longo prazo com baixo custo",
        "Amazon S3": "Armazenamento de objetos na nuvem",
        "Lifecycle Policy": "Regras para mover ou excluir arquivos",
        "Cross-Region Replication": "Replica objetos S3 em outra região",
        "Cache Behavior": "Define como o CloudFront armazena conteúdo",
        "Storage Class": "Define o tipo de armazenamento no S3"
    }
    return servicos.get(servico)
