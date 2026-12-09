---
title: 万户 OA upload.jsp 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 万户
product: 万户OA
published: '2024-07-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RBb-5H7QoLKby8EWizYmQVeY2TRDRwb92-e-co4TUl_Uy1QWyELMOoMLeTOz5pL2xQaPEbtkAs4kFhTNK9ylrdHCMwHda2j-
references:
- https://gobysec.net/updates#Wanhu
---

# 万户 OA upload.jsp 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RBb-5H7QoLKby8EWizYmQVeY2TRDRwb92-e-co4TUl_Uy1QWyELMOoMLeTOz5pL2xQaPEbtkAs4kFhTNK9ylrdHCMwHda2j-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：万户OA
- **收录日期**：2024-07-10
- **PoC 状态**：Not yet public

## 描述

万户ezOFFICE协同管理平台是一个综合信息基础应用平台。&nbsp;万户ezOFFICE协同办公系统 upload.jsp 接口存在文件上传漏洞，攻击者可以不受限制地上传具有危险类型的文件，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Wanhu
