---
title: 畅捷通TPLUS AccountClearControler SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: TPLUS
published: '2025-07-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3l-O05VVFEfdklwe36YilWxZDYoldke8osnRBbIjt4i1YMc7lC3vyCAlhYvWPDjzR3vntbwkB6vgybqwOEbvdymTeA9JMH3ftvrlSDXR5g
references:
- https://www.cnblogs.com/Domren/articles/19169247
- https://www.cnblogs.com/0day-li/p/19007070
- https://cn-sec.com/archives/2578791.html
- https://blog.csdn.net/m0_62828084/article/details/145728874
- https://www.cnblogs.com/pursue-security/p/17684691.html
- https://github.com/Sweelg/QVD-2023-13612_TPlus-SQLvuln
- https://www.secrss.com/articles/55577
- https://bbs.chaitin.cn/topic/506
- https://blog.nsfocus.net/t-sql/
- https://cn-sec.com/archives/1865353.html
---

# 畅捷通TPLUS AccountClearControler SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3l-O05VVFEfdklwe36YilWxZDYoldke8osnRBbIjt4i1YMc7lC3vyCAlhYvWPDjzR3vntbwkB6vgybqwOEbvdymTeA9JMH3ftvrlSDXR5g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：TPLUS
- **收录日期**：2025-07-04
- **PoC 状态**：Not yet public

## 描述

畅捷通T+的某后台功能点只校验了权限，未对用户的输入进行过滤，导致在权限绕过后存在SQL注入漏洞，利用此漏洞攻击者最终可以实现远程命令执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/Domren/articles/19169247
- https://www.cnblogs.com/0day-li/p/19007070
- https://cn-sec.com/archives/2578791.html
- https://blog.csdn.net/m0_62828084/article/details/145728874
- https://www.cnblogs.com/pursue-security/p/17684691.html
- https://github.com/Sweelg/QVD-2023-13612_TPlus-SQLvuln
- https://www.secrss.com/articles/55577
- https://bbs.chaitin.cn/topic/506
- https://blog.nsfocus.net/t-sql/
- https://cn-sec.com/archives/1865353.html
