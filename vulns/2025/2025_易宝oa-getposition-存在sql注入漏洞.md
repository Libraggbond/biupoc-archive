---
title: 易宝OA-getPosition-存在sql注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 易宝
product: 易宝OA
published: '2025-07-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2EsQf_gcl-z0nE7JCjOPtvMibn9u3GTgH2JfDV6SADRBLSWg9kPbqvgCvh0dyIkoa32B24mnd7t7kYWGgRRYnNkH8K5g
references:
- https://github.com/kk12-30/2025hvv/blob/main/%E6%98%93%E5%AE%9B/%E6%98%93%E5%AE%9BOA-getPosition%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5.txt
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.tutusec.com/author/3/page/17?tab=post&orderby=sales_volume&status=publish
- https://www.tutusec.com/author/3/page/29?tab=post&orderby=sales_volume&status=moderator
---

# 易宝OA-getPosition-存在sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2EsQf_gcl-z0nE7JCjOPtvMibn9u3GTgH2JfDV6SADRBLSWg9kPbqvgCvh0dyIkoa32B24mnd7t7kYWGgRRYnNkH8K5g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：易宝OA
- **收录日期**：2025-07-03
- **PoC 状态**：Not yet public

## 描述

易宝OA getPosition 接口存在SQL注入漏洞，未经身份验证的恶意攻击者利用 SQL注入漏洞获取数据库中的信息，攻击者甚至可以在高权限下向服务器写入命令，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/kk12-30/2025hvv/blob/main/%E6%98%93%E5%AE%9B/%E6%98%93%E5%AE%9BOA-getPosition%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5.txt
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.tutusec.com/author/3/page/17?tab=post&orderby=sales_volume&status=publish
- https://www.tutusec.com/author/3/page/29?tab=post&orderby=sales_volume&status=moderator
