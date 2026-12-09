---
title: 预拌砼综合管理系统Download.ashx存在任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: ''
product: 预拌砼综合管理系统
published: '2026-03-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Js_NhEFYlk5SnVowUvD8XJoiDucCGGd1XL42ORURPC_iDQzfZ1MrYgDab4nV2MOFKOxhBfixJrR5J10cGnIysTxDbKYXfEjqHD1Lg3OwqedJpGJR5UfKtMPtoF3nTI9Nig
references:
- https://ddpoc.com/DVB-2026-10922.html
- https://cn.t00ls.com/articles-75027.html
- https://github.com/eeeeeeeeee-code/POC
- https://www.ddpoc.com/DVB-2026-10921.html
- https://www.ddpoc.com/DVB-2026-10752.html
- https://ddpoc.com/DVB-2026-10923.html
- http://152.67.113.27/articles/%E6%9C%80%E6%96%B0POC%E6%B1%87%E6%80%BB+%E2%80%94+2026%E5%B9%B44%E6%9C%88%E5%A4%9A%E4%BA%A7%E5%93%81%E5%A4%9A%E7%B1%BB%E5%9E%8B%E9%80%9F%E9%80%92%E4%B8%8E%E5%BA%94%E6%80%A5%E5%BB%BA%E8%AE%AE_14079896_csdn.html
---

# 预拌砼综合管理系统Download.ashx存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Js_NhEFYlk5SnVowUvD8XJoiDucCGGd1XL42ORURPC_iDQzfZ1MrYgDab4nV2MOFKOxhBfixJrR5J10cGnIysTxDbKYXfEjqHD1Lg3OwqedJpGJR5UfKtMPtoF3nTI9Nig) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：预拌砼综合管理系统
- **收录日期**：2026-03-08
- **PoC 状态**：Not yet public

## 描述

预拌砼综合管理系统的Download.ashx接口在处理用户提交的文件路径参数时缺乏严格的校验和过滤，导致存在路径遍历漏洞。攻击者可构造诸如“../../”等穿越字符，将本不应暴露的服务器敏感文件路径传递给接口，从而实现任意文件读取，比如读取配置文件、日志文件等敏感数据，进而可能辅助后续的其他攻击操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2026-10922.html
- https://cn.t00ls.com/articles-75027.html
- https://github.com/eeeeeeeeee-code/POC
- https://www.ddpoc.com/DVB-2026-10921.html
- https://www.ddpoc.com/DVB-2026-10752.html
- https://ddpoc.com/DVB-2026-10923.html
- http://152.67.113.27/articles/%E6%9C%80%E6%96%B0POC%E6%B1%87%E6%80%BB+%E2%80%94+2026%E5%B9%B44%E6%9C%88%E5%A4%9A%E4%BA%A7%E5%93%81%E5%A4%9A%E7%B1%BB%E5%9E%8B%E9%80%9F%E9%80%92%E4%B8%8E%E5%BA%94%E6%80%A5%E5%BB%BA%E8%AE%AE_14079896_csdn.html
