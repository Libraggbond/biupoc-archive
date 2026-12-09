---
title: 苹果IOS端IPA签名工具 /api/sign/sign 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: apple
product: 苹果IOS端IPA签名工具
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0OulkB42LqlQ05KMsGCqKBNwx8KnjTEcJKrK9PBO8JIvwWPcKkHbBU-yGn-82WcUaAXlIHQhmPWqP8_BF7iEFXJ4hJ6PJ5yUKCmV45vTF8eEDKXFsQ
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E5%88%86%E5%8F%91%E7%AD%BE%E5%90%8D%E7%B3%BB%E7%BB%9F/%E8%8B%B9%E6%9E%9CIOS%E7%AB%AFIPA%E7%AD%BE%E5%90%8D%E5%B7%A5%E5%85%B7Sign.php%E5%89%8D%E5%8F%B0%E4%BB%BB%E6%84%8F%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3386102.html
- https://cn-sec.com/archives/3381270.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%88%86%E5%8F%91%E7%AD%BE%E5%90%8D%E7%B3%BB%E7%BB%9F/%E8%8B%B9%E6%9E%9CIOS%E7%AB%AFIPA%E7%AD%BE%E5%90%8D%E5%B7%A5%E5%85%B7request_post%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.tutusec.com/1339.html
- https://cn-sec.com/archives/3218356.html
---

# 苹果IOS端IPA签名工具 /api/sign/sign 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0OulkB42LqlQ05KMsGCqKBNwx8KnjTEcJKrK9PBO8JIvwWPcKkHbBU-yGn-82WcUaAXlIHQhmPWqP8_BF7iEFXJ4hJ6PJ5yUKCmV45vTF8eEDKXFsQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：苹果IOS端IPA签名工具
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

苹果IOS端IPA签名工具的/api/sign/sign接口存在任意命令执行漏洞，攻击者可以通过该漏洞在系统上执行任意命令，从而可能导致系统被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E5%88%86%E5%8F%91%E7%AD%BE%E5%90%8D%E7%B3%BB%E7%BB%9F/%E8%8B%B9%E6%9E%9CIOS%E7%AB%AFIPA%E7%AD%BE%E5%90%8D%E5%B7%A5%E5%85%B7Sign.php%E5%89%8D%E5%8F%B0%E4%BB%BB%E6%84%8F%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3386102.html
- https://cn-sec.com/archives/3381270.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%88%86%E5%8F%91%E7%AD%BE%E5%90%8D%E7%B3%BB%E7%BB%9F/%E8%8B%B9%E6%9E%9CIOS%E7%AB%AFIPA%E7%AD%BE%E5%90%8D%E5%B7%A5%E5%85%B7request_post%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.tutusec.com/1339.html
- https://cn-sec.com/archives/3218356.html
