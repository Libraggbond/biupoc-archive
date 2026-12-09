---
title: 秒优科技-供应链管理系统 /Content/page/attachmentImg.aspx 文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: ''
product: 秒优科技-供应链管理系统
published: '2026-04-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FMfeF6Ssx87BxfokHZXYKUJ1jWTZVBiNK_3fESzyXlzodyTM6xAAPKwEcnvN5cJu1kMZaF_cFGDaHRx3R1gBNKetu0TAFCVk2AUgX5Nw-NTEL8nLeRrIUJp2t-oX6kjL7ErmNAm6Aa_CVN-WJk6amyE
references:
- https://www.ddpoc.com/DVB-2026-11147.html
- https://ddpoc.com/
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%A7%92%E4%BC%98%E7%A7%91%E6%8A%80/%E7%A7%92%E4%BC%98%E7%A7%91%E6%8A%80-%E4%BE%9B%E5%BA%94%E9%93%BE%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FdoAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 秒优科技-供应链管理系统 /Content/page/attachmentImg.aspx 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FMfeF6Ssx87BxfokHZXYKUJ1jWTZVBiNK_3fESzyXlzodyTM6xAAPKwEcnvN5cJu1kMZaF_cFGDaHRx3R1gBNKetu0TAFCVk2AUgX5Nw-NTEL8nLeRrIUJp2t-oX6kjL7ErmNAm6Aa_CVN-WJk6amyE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：秒优科技-供应链管理系统
- **收录日期**：2026-04-24
- **PoC 状态**：Not yet public

## 描述

云供应链管理系统的 /Content/page/attachmentImg.aspx接口存在信息泄露漏洞，攻击者可通过imgName参数构造路径穿越序列（../），读取服务器上的配置文件，泄露数据库连接字符串、内网地址、API密钥等敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-11147.html
- https://ddpoc.com/
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%A7%92%E4%BC%98%E7%A7%91%E6%8A%80/%E7%A7%92%E4%BC%98%E7%A7%91%E6%8A%80-%E4%BE%9B%E5%BA%94%E9%93%BE%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FdoAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
