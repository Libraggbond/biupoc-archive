---
title: 禅道 zahost-create.html 存在命令执行漏洞
cve: ''
severity: 中危
type: 认证绕过/未认证,SQL注入
vendor: 禅道
product: 禅道zahost
published: '2025-09-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5MgBe9NUY4oI_utHIGVE8NIlN2jyIdq_1MDdSKKUXg9maoMn3aTbVVIwnmxW-WV_GowuGKQRhhKIwnidQh7of_-mFvafUZfMRXd4NNg
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E7%A6%85%E9%81%93-zahost-create.html-%E5%90%8E%E5%8F%B0%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/hetianlab/p/17662940.html
- https://ddpoc.com/DVB-2025-10104.html
- https://github.com/zan8in/pocwiki/blob/main/%E7%A6%85%E9%81%93_v18.0-v18.3_%E5%AD%98%E5%9C%A8%E5%90%8E%E5%8F%B0%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2023-4047.html
- https://github.com/Threekiii/Awesome-POC
- https://zhuanlan.zhihu.com/p/622050639
---

# 禅道 zahost-create.html 存在命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5MgBe9NUY4oI_utHIGVE8NIlN2jyIdq_1MDdSKKUXg9maoMn3aTbVVIwnmxW-WV_GowuGKQRhhKIwnidQh7of_-mFvafUZfMRXd4NNg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：认证绕过/未认证,SQL注入
- **影响产品**：禅道zahost
- **收录日期**：2025-09-01
- **PoC 状态**：Not yet public

## 描述

禅道项目管理系统 v18.0-v18.3 版本 module/zahost/model.php 中，ping 函数未对传入参数 $address进行校验，导致后台命令执行。攻击者可以利用该漏洞执行任意命令进而控制整个服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E7%A6%85%E9%81%93-zahost-create.html-%E5%90%8E%E5%8F%B0%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/hetianlab/p/17662940.html
- https://ddpoc.com/DVB-2025-10104.html
- https://github.com/zan8in/pocwiki/blob/main/%E7%A6%85%E9%81%93_v18.0-v18.3_%E5%AD%98%E5%9C%A8%E5%90%8E%E5%8F%B0%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2023-4047.html
- https://github.com/Threekiii/Awesome-POC
- https://zhuanlan.zhihu.com/p/622050639
