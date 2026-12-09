---
title: Supermap iServer /iserver/output/../WEB-IN%2546/iserver-system.xml 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取,AI
vendor: ''
product: Supermap iServer
published: '2025-05-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uFXIg3hO_K-znAR82N4I8_I-uxzuiCL8vBV7iaalSuSxPJ2tDQ4ijFY8pKVtSfHTbdRtg67AuLmOVitLZxha-2wFlVzdP0TH3jYqNpQEEx5u9pX0XjYw3mhHZrrUkQROLeOL6Fw
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Supermap%20iServer/Supermap%20iServer%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/4123478.html
- http://ask.supermap.com/157217
- http://ask.supermap.com/156005
- https://ddpoc.com/DVB-2024-7833.html
- https://www.gm7.org/archives/64579
- https://www.gm7.org/archives/90249
- http://ask.supermap.com/162039
---

# Supermap iServer /iserver/output/../WEB-IN%2546/iserver-system.xml 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uFXIg3hO_K-znAR82N4I8_I-uxzuiCL8vBV7iaalSuSxPJ2tDQ4ijFY8pKVtSfHTbdRtg67AuLmOVitLZxha-2wFlVzdP0TH3jYqNpQEEx5u9pX0XjYw3mhHZrrUkQROLeOL6Fw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取,AI
- **影响产品**：Supermap iServer
- **收录日期**：2025-05-16
- **PoC 状态**：Not yet public

## 描述

北京超图软件股份有限公司是一家聚焦地理信息软件和空间智能领域的基础软件与应用软件厂商。Supermap iServer 存在文件读取漏洞，攻击者可以通过访问特定路径读取敏感文件，如用于认证的 tokenKey，从而可能导致未授权访问和数据泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Supermap%20iServer/Supermap%20iServer%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/4123478.html
- http://ask.supermap.com/157217
- http://ask.supermap.com/156005
- https://ddpoc.com/DVB-2024-7833.html
- https://www.gm7.org/archives/64579
- https://www.gm7.org/archives/90249
- http://ask.supermap.com/162039
