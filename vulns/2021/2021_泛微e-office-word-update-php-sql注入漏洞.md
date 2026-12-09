---
title: 泛微e-office word_update.php SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微E-Office
published: '2021-04-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/I4UhpkYyvBi8zcl9TtCX3DwbRQ3mqNbYSEe7e035rYntKEsd6PeQiDVGJbPw_qK8fwZCAGdpNx8NAIvGZbqjBQcJafmwfJM8-g
references:
- https://www.ddpoc.com/DVB-2021-2404.html
---

# 泛微e-office word_update.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/I4UhpkYyvBi8zcl9TtCX3DwbRQ3mqNbYSEe7e035rYntKEsd6PeQiDVGJbPw_qK8fwZCAGdpNx8NAIvGZbqjBQcJafmwfJM8-g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微E-Office
- **收录日期**：2021-04-28
- **PoC 状态**：Not yet public

## 描述

泛微e-office系统是标准、易用、快速部署上线的专业协同OA软件,国内协同OA办公领域领导品牌,致力于为企业用户提供专业OA办公系统、移动OA应用等协同OA整体解决方案。泛微content_3.php存在SQL注入漏洞，黑客可以直接执行SQL语句，从而控制整个服务器：获取数据、修改数据、删除数据等

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2404.html
