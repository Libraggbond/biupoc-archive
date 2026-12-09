---
title: 顺景ERP /api/TMScmQuote/GetFile 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 顺景ERP
published: '2024-12-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WtUkSmKP-DOwqxSgRGwy6Pg3py-FVThsfRWIXJCoAhhbLYF4iQ_U6hNEUOdyPdT-AaUkkCXJBleT_Q3wsC_leovJUIaI7t1CWcH4X7qA-A
references:
- https://blog.csdn.net/qq_41904294/article/details/144240111
- https://github.com/DarkZ8854/ppp2/blob/main/wpoc/%E9%A1%BA%E6%99%AFERP/%E9%A1%BA%E6%99%AFERP%E7%B3%BB%E7%BB%9FFullGuidFileName%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3852565.html
- https://www.ddpoc.com/DVB-2024-8533.html
- https://blog.csdn.net/xc_214/article/details/144074623
- https://download.csdn.net/blog/column/12280842/146328418
- https://www.ddpoc.com/DVB-2024-8511.html
---

# 顺景ERP /api/TMScmQuote/GetFile 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WtUkSmKP-DOwqxSgRGwy6Pg3py-FVThsfRWIXJCoAhhbLYF4iQ_U6hNEUOdyPdT-AaUkkCXJBleT_Q3wsC_leovJUIaI7t1CWcH4X7qA-A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：顺景ERP
- **收录日期**：2024-12-06
- **PoC 状态**：Not yet public

## 描述

顺景ERP是一款功能全面、高度集成、易于扩展的企业管理软件，广泛应用于制造企业的智能化管理。该漏洞存在于顺景ERP的TMScmQuote/GetFile接口中，攻击者可以通过构造恶意请求读取系统中的任意文件（如数据库配置文件、系统配置文件等），从而导致敏感信息泄露，进一步可能被利用进行更严重的攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/qq_41904294/article/details/144240111
- https://github.com/DarkZ8854/ppp2/blob/main/wpoc/%E9%A1%BA%E6%99%AFERP/%E9%A1%BA%E6%99%AFERP%E7%B3%BB%E7%BB%9FFullGuidFileName%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3852565.html
- https://www.ddpoc.com/DVB-2024-8533.html
- https://blog.csdn.net/xc_214/article/details/144074623
- https://download.csdn.net/blog/column/12280842/146328418
- https://www.ddpoc.com/DVB-2024-8511.html
