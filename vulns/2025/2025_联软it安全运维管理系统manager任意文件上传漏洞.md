---
title: 联软IT安全运维管理系统manager任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 联软IT安全运维管理系统
published: '2025-01-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/r7-S_xZ4SQdzJrAcFmSIANhEHTnMMaB6GgcIVT4l1TDTaEcoZ53VlCivmeqvBw9Z5tgxadpRiWcQT7kDFLM_lUM7YeryJ9K5HJYt9KyMkbQy8tOd13qayRfi
references:
- https://www.secevery.com/toBugInfo?id=1877202356708098050
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E8%81%94%E8%BD%AF%E7%A7%91%E6%8A%80/%E8%81%94%E8%BD%AF%E5%87%86%E5%85%A5%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/
- https://stack.chaitin.com/vuldb/detail/45daefa8-884b-4ff0-be04-60bfd36ce78c
- https://wiki.y1ng.org/0x2_%20%E5%A8%81%E8%83%81%E7%8B%A9%E7%8C%8E/2x3_%E5%88%9D%E5%A7%8B%E8%AE%BF%E9%97%AE/T1190-%E8%81%94%E8%BD%AF%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0/
- https://www.ddpoc.com/DVB-2023-5624.html
- https://github.com/Nriver/wy876-POC
---

# 联软IT安全运维管理系统manager任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r7-S_xZ4SQdzJrAcFmSIANhEHTnMMaB6GgcIVT4l1TDTaEcoZ53VlCivmeqvBw9Z5tgxadpRiWcQT7kDFLM_lUM7YeryJ9K5HJYt9KyMkbQy8tOd13qayRfi) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：联软IT安全运维管理系统
- **收录日期**：2025-01-09
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1877202356708098050
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E8%81%94%E8%BD%AF%E7%A7%91%E6%8A%80/%E8%81%94%E8%BD%AF%E5%87%86%E5%85%A5%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/
- https://stack.chaitin.com/vuldb/detail/45daefa8-884b-4ff0-be04-60bfd36ce78c
- https://wiki.y1ng.org/0x2_%20%E5%A8%81%E8%83%81%E7%8B%A9%E7%8C%8E/2x3_%E5%88%9D%E5%A7%8B%E8%AE%BF%E9%97%AE/T1190-%E8%81%94%E8%BD%AF%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0/
- https://www.ddpoc.com/DVB-2023-5624.html
- https://github.com/Nriver/wy876-POC
