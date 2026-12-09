---
title: Smartbi RMISrevlet ScheduleSDK 远程代码执行漏洞
cve: ''
severity: 中危
type: Code-execution
vendor: smartbi
product: Smartbi
published: '2024-08-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KGaGfZ6oNtkbzFHxon5R-zPFaf7zFelnr9OwqTmehtegL23PwkPVCbiy7sDOiFRPn6x-2JcrdsbBvG-VqrUqNchV7sD9K2SokUqefCHmXaKXZw
references:
- https://cn-sec.com/archives/4381553.html
- https://cn-sec.com/archives/4386748.html
- https://cn-sec.com/archives/3314493.html
- https://www.vulncheck.com/advisories/smartbi-rmiservlet-unrestricted-file-upload-rce
- https://www.freebuf.com/articles/web/445329.html
- https://www.oschina.net/news/255028
- https://zone.huoxian.cn/d/2817-smartbi
- https://www.venustech.com.cn/new_type/aqtg/20230824/26133.html
- https://www.secrss.com/articles/82146
- https://sechub.in/view/3105741
- http://mp.weixin.qq.com/s/tBkU0GoH4F1eK9JvP3u04w
- https://zone.ci/e/tags/?tagname=smartbi
- https://www.smartbi.com.cn/patchinfo
- https://github.com/advisories/GHSA-75gf-3x5v-8fcm
- https://cn-sec.com/archives/3314613.html
- https://www.oschina.net/comment/news/255028
- https://dev.to/sharon_42e16b8da44dabde6d/smartbi-rce-vulnerability-patch-fast-before-hackers-do-oj5
- https://cn-sec.com/archives/4383439.html
---

# Smartbi RMISrevlet ScheduleSDK 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KGaGfZ6oNtkbzFHxon5R-zPFaf7zFelnr9OwqTmehtegL23PwkPVCbiy7sDOiFRPn6x-2JcrdsbBvG-VqrUqNchV7sD9K2SokUqefCHmXaKXZw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Code-execution
- **影响产品**：Smartbi
- **收录日期**：2024-08-07
- **PoC 状态**：Not yet public

## 描述

Smartbi存在远程代码执行漏洞，该漏洞是由于RMISrevlet接口对用户的请求验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4381553.html
- https://cn-sec.com/archives/4386748.html
- https://cn-sec.com/archives/3314493.html
- https://www.vulncheck.com/advisories/smartbi-rmiservlet-unrestricted-file-upload-rce
- https://www.freebuf.com/articles/web/445329.html
- https://www.oschina.net/news/255028
- https://zone.huoxian.cn/d/2817-smartbi
- https://www.venustech.com.cn/new_type/aqtg/20230824/26133.html
- https://www.secrss.com/articles/82146
- https://sechub.in/view/3105741
- http://mp.weixin.qq.com/s/tBkU0GoH4F1eK9JvP3u04w
- https://zone.ci/e/tags/?tagname=smartbi
- https://www.smartbi.com.cn/patchinfo
- https://github.com/advisories/GHSA-75gf-3x5v-8fcm
- https://cn-sec.com/archives/3314613.html
- https://www.oschina.net/comment/news/255028
- https://dev.to/sharon_42e16b8da44dabde6d/smartbi-rce-vulnerability-patch-fast-before-hackers-do-oj5
- https://cn-sec.com/archives/4383439.html
