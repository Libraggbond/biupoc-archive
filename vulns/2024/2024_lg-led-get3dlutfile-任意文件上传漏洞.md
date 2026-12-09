---
title: LG LED get3DLutFile 任意文件上传漏洞
cve: ''
severity: 中危
type: Dir-traversal
vendor: ''
product: LG LED
published: '2024-08-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jKuDSehRs9i-k3F6sSIhpyLirD-zP7YswVnG2_pJeZ4saBQOUZA71YqjXr-O5zf70PXEGKA_UmHo_nZ2cX5Dl8AaaFV638Q
references: []
---

# LG LED get3DLutFile 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jKuDSehRs9i-k3F6sSIhpyLirD-zP7YswVnG2_pJeZ4saBQOUZA71YqjXr-O5zf70PXEGKA_UmHo_nZ2cX5Dl8AaaFV638Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Dir-traversal
- **影响产品**：LG LED
- **收录日期**：2024-08-14
- **PoC 状态**：Not yet public

## 描述

LG LED Assistant 是设置 LG LED灯光最简单、最方便的软件。LG LED get3DLutFile存在任意文件删除漏洞，此漏洞是由于get3DLutFile对请求中的参数数据验证不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
