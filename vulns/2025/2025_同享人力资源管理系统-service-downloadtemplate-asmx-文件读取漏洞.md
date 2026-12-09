---
title: 同享人力资源管理系统 /Service/DownloadTemplate.asmx 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 同享人力资源管理系统
published: '2025-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/D1A-vSWeoFvLYVKrebYwfFOFG5awvuk59rfBxCDe91kZNkYQYC7A_THFk4iSMhaTPmNBEXEqcRuX80hDkkBd8p3UTNHDdCZGpl7-rnYoKII9KYT9TQtTgJcILo9r4wTepS2Hz1n9ISQLQes
references:
- https://cn-sec.com/archives/3029143.html
- https://cn-sec.com/archives/2966437.html
- https://cn-sec.com/archives/3028561.html
- https://blog.csdn.net/weixin_45790890/article/details/141137476
- https://cn-sec.com/archives/tag/%E5%90%8C%E4%BA%AB%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F
- https://blog.csdn.net/wan___she__pi/article/details/141460663
---

# 同享人力资源管理系统 /Service/DownloadTemplate.asmx 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/D1A-vSWeoFvLYVKrebYwfFOFG5awvuk59rfBxCDe91kZNkYQYC7A_THFk4iSMhaTPmNBEXEqcRuX80hDkkBd8p3UTNHDdCZGpl7-rnYoKII9KYT9TQtTgJcILo9r4wTepS2Hz1n9ISQLQes) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：同享人力资源管理系统
- **收录日期**：2025-11-28
- **PoC 状态**：Not yet public

## 描述

同享人力资源管理系统存在任意文件读取漏洞，攻击者可通过向/Service/DownloadTemplate.asmx发送SOAP请求，利用路径遍历读取服务器敏感文件，响应内容需Base64解码后查看。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3029143.html
- https://cn-sec.com/archives/2966437.html
- https://cn-sec.com/archives/3028561.html
- https://blog.csdn.net/weixin_45790890/article/details/141137476
- https://cn-sec.com/archives/tag/%E5%90%8C%E4%BA%AB%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F
- https://blog.csdn.net/wan___she__pi/article/details/141460663
