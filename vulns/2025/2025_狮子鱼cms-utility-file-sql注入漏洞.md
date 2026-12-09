---
title: 狮子鱼CMS /Utility/file SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 狮子鱼CMS
published: '2025-03-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BJbXdkBiX1r4yLp_AvelZRPFylqHk1s2qtKCbkcOBlzzuTolh3w9iwulTvrVb3QypKNA2Qgufiz2BPl-KChJuVMv3-Ln
references:
- https://www.ddpoc.com/DVB-2025-8984.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cms/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS-ApiController.class.php-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_42633229/article/details/117070546
- https://avd.aliyun.com/detail?id=AVD-2021-4328
- https://qkl.seebug.org/vuldb/ssvid-99356
- https://www.saury.net/comprehensive/docs/cms-poc
- https://vuldb.com/zh/?id.222223
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cms/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS-ApigoodController.class.php-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 狮子鱼CMS /Utility/file SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BJbXdkBiX1r4yLp_AvelZRPFylqHk1s2qtKCbkcOBlzzuTolh3w9iwulTvrVb3QypKNA2Qgufiz2BPl-KChJuVMv3-Ln) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：狮子鱼CMS
- **收录日期**：2025-03-19
- **PoC 状态**：Not yet public

## 描述

狮子鱼CMS是以小程序为载体，快速搭建社区社群社交资源的社区团购平台，用于帮助商家集中运营管理。狮子鱼CMS/Utility/file存在SQL注入漏洞，攻击者可通过该漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-8984.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cms/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS-ApiController.class.php-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_42633229/article/details/117070546
- https://avd.aliyun.com/detail?id=AVD-2021-4328
- https://qkl.seebug.org/vuldb/ssvid-99356
- https://www.saury.net/comprehensive/docs/cms-poc
- https://vuldb.com/zh/?id.222223
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cms/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS-ApigoodController.class.php-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
