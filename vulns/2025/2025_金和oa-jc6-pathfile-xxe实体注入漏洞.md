---
title: 金和OA jc6 PathFile XXE实体注入漏洞
cve: ''
severity: 高危
type: XXE
vendor: 金和
product: 金和OA
published: '2025-06-17 18:18:07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hbRgjFDdgTtQj026HY5aFRN1FZhObw5zRrHvucpLYLB1kyUmKYf68OVZB3PVgivQbm0_6-Li-5lGv8Pvqpyb60oG9o0LRg
references:
- http://cn-sec.com/archives/4584913.html
- https://www.wlaqsys.com/archives/11789
- https://www.tutusec.com/2013.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ActionDataSet%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://www.wlaqsys.com/archives/11724
- https://www.yingjikeji.cn/sys-nd/667.html
- https://www.tutusec.com/author/3/page/25
- https://www.gm7.org/archives/32778
---

# 金和OA jc6 PathFile XXE实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hbRgjFDdgTtQj026HY5aFRN1FZhObw5zRrHvucpLYLB1kyUmKYf68OVZB3PVgivQbm0_6-Li-5lGv8Pvqpyb60oG9o0LRg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XXE
- **影响产品**：金和OA
- **收录日期**：2025-06-17 18:18:07
- **PoC 状态**：Not yet public

## 描述

XXE漏洞，即XML外部实体注入漏洞，是由于应用程序处理XML输入时，未正确配置或过滤外部实体引用导致的安全漏洞。攻击者可以通过构造恶意XML数据，导致服务器端信息泄露、拒绝服务攻击、远程代码执行等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- http://cn-sec.com/archives/4584913.html
- https://www.wlaqsys.com/archives/11789
- https://www.tutusec.com/2013.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ActionDataSet%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://www.wlaqsys.com/archives/11724
- https://www.yingjikeji.cn/sys-nd/667.html
- https://www.tutusec.com/author/3/page/25
- https://www.gm7.org/archives/32778
