---
title: ecshop3.x 代码执行
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: SHOP++
published: '2022-06-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/o636Jcta1hs85OZ3vXzKtnfyfXWZ6c6ckfq_IavHc-mbr-9Un5sCHSLAvq0TU0o
references:
- https://www.ddpoc.com/DVB-2022-3692.html
---

# ecshop3.x 代码执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/o636Jcta1hs85OZ3vXzKtnfyfXWZ6c6ckfq_IavHc-mbr-9Un5sCHSLAvq0TU0o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：SHOP++
- **收录日期**：2022-06-20
- **PoC 状态**：Not yet public

## 描述

问题发生在user.php的display函数，模版变量可控，导致注入，配合注入可达到远程代码执行

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3692.html
