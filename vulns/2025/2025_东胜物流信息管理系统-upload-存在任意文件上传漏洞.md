---
title: 东胜物流信息管理系统 Upload 存在任意文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: 东胜
product: 东胜物流管理软件
published: '2025-07-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BaHx7hsw64o9U6vQpjJrkXJxufkMw-wdt01Lgmfw9apdrtMH96zqhbNCfiAYLg_TKfr3qxuNjzJM1c0IsgpuUQsW-R2ZaIMdncBrVjG2YA_ErSUmyYKNDuCSs02KsSQ
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6CertUpload%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7474.html
- https://www.ihonker.com/thread-33364-1-1.html
- https://www.secevery.com/toBugInfo?id=1858456344556519425
- https://ddpoc.com/DVB-2025-9570.html
- https://cn-sec.com/archives/4930856.html
- https://mrxn.net/jswz/dongsheng-SoftMng-FileInputHandler-Upload-RCE.html
- https://www.ddpoc.com/DVB-2022-3888.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
---

# 东胜物流信息管理系统 Upload 存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BaHx7hsw64o9U6vQpjJrkXJxufkMw-wdt01Lgmfw9apdrtMH96zqhbNCfiAYLg_TKfr3qxuNjzJM1c0IsgpuUQsW-R2ZaIMdncBrVjG2YA_ErSUmyYKNDuCSs02KsSQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：东胜物流管理软件
- **收录日期**：2025-07-08
- **PoC 状态**：Not yet public

## 描述

东胜物流信息管理系统 Upload 存在任意文件上传漏洞，攻击者利用该漏洞上传恶意文件，进而控制整个服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6CertUpload%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7474.html
- https://www.ihonker.com/thread-33364-1-1.html
- https://www.secevery.com/toBugInfo?id=1858456344556519425
- https://ddpoc.com/DVB-2025-9570.html
- https://cn-sec.com/archives/4930856.html
- https://mrxn.net/jswz/dongsheng-SoftMng-FileInputHandler-Upload-RCE.html
- https://www.ddpoc.com/DVB-2022-3888.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
