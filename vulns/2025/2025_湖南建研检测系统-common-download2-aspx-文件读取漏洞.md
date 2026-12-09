---
title: 湖南建研检测系统 /Common/DownLoad2.aspx 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取,AI
vendor: ''
product: 湖南建研检测系统
published: '2025-05-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xP1b_Y2xVE3b0yQ4O3cDPP_Vhv2E24BjJ0KYm_KeAiXyGtLPxkW7dSXQ0feA2Jz_7WZ6ypf4zbySOkXv1kkJc2EsBO3c6U2JfJVUW90Axu0sCTI1IuDVuYK8MIGB
references:
- https://github.com/Sec-Fork/POC-20241008/blob/main/%E6%B9%96%E5%8D%97%E5%BB%BA%E7%A0%94%E6%A3%80%E6%B5%8B%E7%B3%BB%E7%BB%9F/%E6%B9%96%E5%8D%97%E5%BB%BA%E7%A0%94%E6%A3%80%E6%B5%8B%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8DownLoad2.aspx%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2782989.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B9%96%E5%8D%97%E5%BB%BA%E7%A0%94%E6%A3%80%E6%B5%8B%E7%B3%BB%E7%BB%9F/%E6%B9%96%E5%8D%97%E5%BB%BA%E7%A0%94%E6%A3%80%E6%B5%8B%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8DownLoad2.aspx%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/Nriver/wy876-POC
- https://www.6cloudtech.com/portal/article/index/id/1430.html
---

# 湖南建研检测系统 /Common/DownLoad2.aspx 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xP1b_Y2xVE3b0yQ4O3cDPP_Vhv2E24BjJ0KYm_KeAiXyGtLPxkW7dSXQ0feA2Jz_7WZ6ypf4zbySOkXv1kkJc2EsBO3c6U2JfJVUW90Axu0sCTI1IuDVuYK8MIGB) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取,AI
- **影响产品**：湖南建研检测系统
- **收录日期**：2025-05-16
- **PoC 状态**：Not yet public

## 描述

湖南建研检测系统存在任意文件读取漏洞，攻击者可以通过发送特制的请求读取服务器上的任意文件，例如配置文件或敏感信息文件。这可能导致敏感信息泄露，进一步引发更严重的安全问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20241008/blob/main/%E6%B9%96%E5%8D%97%E5%BB%BA%E7%A0%94%E6%A3%80%E6%B5%8B%E7%B3%BB%E7%BB%9F/%E6%B9%96%E5%8D%97%E5%BB%BA%E7%A0%94%E6%A3%80%E6%B5%8B%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8DownLoad2.aspx%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2782989.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B9%96%E5%8D%97%E5%BB%BA%E7%A0%94%E6%A3%80%E6%B5%8B%E7%B3%BB%E7%BB%9F/%E6%B9%96%E5%8D%97%E5%BB%BA%E7%A0%94%E6%A3%80%E6%B5%8B%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8DownLoad2.aspx%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/Nriver/wy876-POC
- https://www.6cloudtech.com/portal/article/index/id/1430.html
