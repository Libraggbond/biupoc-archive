---
title: 西软云XMS /XopServerRS/rest/futurehotel/operate XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入,两高一弱2025
vendor: ''
product: 西软云XMS
published: '2025-07-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/S9p3aMOJUH2ycRkaUKVKuycXqCxo4LVQLH_NelFF-XSYhKXi51zl9HeAmQwHsJLyqLsdeWN7s9ggtYA-txdJlqI9XeO_AXHxXViE4SmPOU5ps17OfGIZC7i2mw45YacecYGb88QE9nr8yg
references:
- https://blog.csdn.net/cobra_cobra/article/details/136406452
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%A5%BF%E8%BD%AF%E4%BA%91/%E8%A5%BF%E8%BD%AF%E4%BA%91XMS-futurehotel-operate%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36334672/article/details/136450129
- https://www.cnblogs.com/Domren/articles/18801804
- https://www.ddpoc.com/DVB-2024-6308.html
- https://github.com/adysec/POC/blob/main/wpoc/%E8%A5%BF%E8%BD%AF%E4%BA%91/%E8%A5%BF%E8%BD%AF%E4%BA%91XMS%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
---

# 西软云XMS /XopServerRS/rest/futurehotel/operate XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/S9p3aMOJUH2ycRkaUKVKuycXqCxo4LVQLH_NelFF-XSYhKXi51zl9HeAmQwHsJLyqLsdeWN7s9ggtYA-txdJlqI9XeO_AXHxXViE4SmPOU5ps17OfGIZC7i2mw45YacecYGb88QE9nr8yg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入,两高一弱2025
- **影响产品**：西软云XMS
- **收录日期**：2025-07-25
- **PoC 状态**：Not yet public

## 描述

西软云XMS是一款酒店管理系统，提供酒店运营管理的全面解决方案。系统的 /XopServerRS/rest/futurehotel/operate 接口存在XML外部实体注入漏洞，攻击者可通过构造恶意的XML数据包，利用该漏洞读取服务器上的敏感信息或执行其他恶意操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/cobra_cobra/article/details/136406452
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%A5%BF%E8%BD%AF%E4%BA%91/%E8%A5%BF%E8%BD%AF%E4%BA%91XMS-futurehotel-operate%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36334672/article/details/136450129
- https://www.cnblogs.com/Domren/articles/18801804
- https://www.ddpoc.com/DVB-2024-6308.html
- https://github.com/adysec/POC/blob/main/wpoc/%E8%A5%BF%E8%BD%AF%E4%BA%91/%E8%A5%BF%E8%BD%AF%E4%BA%91XMS%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
