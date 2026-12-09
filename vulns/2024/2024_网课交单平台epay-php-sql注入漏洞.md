---
title: 网课交单平台epay.php SQL注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: ''
product: epay
published: '2024-08-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4YSojlM-a1riyaKmyD3EiV-x5nwqY9AUYxx0V0w4RkQI6z7vver5K4ujJo3zWh9d7L8houLXhDXOB1POuGUeUFKFbs3U
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%BD%91%E8%AF%BE%E4%BA%A4%E5%8D%95%E5%B9%B3%E5%8F%B0/29%E7%BD%91%E8%AF%BE%E4%BA%A4%E5%8D%95%E5%B9%B3%E5%8F%B0epay.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_62828084/article/details/145578393
- https://www.wsisp.com/helps/20831.html
- https://www.ddpoc.com/DVB-2024-7249.html
- https://cn-sec.com/archives/2854138.html
- https://cn-sec.com/archives/2835720.html
- https://hackers.blog.csdn.net/article/details/140718261
- https://wiki.shikangsi.com/list/wiki/?page=60
---

# 网课交单平台epay.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4YSojlM-a1riyaKmyD3EiV-x5nwqY9AUYxx0V0w4RkQI6z7vver5K4ujJo3zWh9d7L8houLXhDXOB1POuGUeUFKFbs3U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：epay
- **收录日期**：2024-08-03
- **PoC 状态**：Not yet public

## 描述

网课交单平台存在SQL注入漏洞。此漏洞是由于epay.php对用户发送的请求缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%BD%91%E8%AF%BE%E4%BA%A4%E5%8D%95%E5%B9%B3%E5%8F%B0/29%E7%BD%91%E8%AF%BE%E4%BA%A4%E5%8D%95%E5%B9%B3%E5%8F%B0epay.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_62828084/article/details/145578393
- https://www.wsisp.com/helps/20831.html
- https://www.ddpoc.com/DVB-2024-7249.html
- https://cn-sec.com/archives/2854138.html
- https://cn-sec.com/archives/2835720.html
- https://hackers.blog.csdn.net/article/details/140718261
- https://wiki.shikangsi.com/list/wiki/?page=60
