---
title: 泛微eoffice_priv_xml.php 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Pp8dVHUyyn1b3kWlWl3hKdSfXkq-e8nzsxF15QsQo_4pXGuf34evRbpHVX2wcx5XpRaztMuwJfsvmzdOmyrQIN1W
references:
- https://www.ddpoc.com/DVB-2021-2202.html
---

# 泛微eoffice_priv_xml.php 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Pp8dVHUyyn1b3kWlWl3hKdSfXkq-e8nzsxF15QsQo_4pXGuf34evRbpHVX2wcx5XpRaztMuwJfsvmzdOmyrQIN1W) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

泛微e-office是泛微公司面向中小型组织推出的OA产品,简单易用高效,部署快、投资少。提供免费试用体验。priv_xml.php文件中par参数经过base64加密传入服务器，服务器解码后直接调用执行，加单引号爆出绝对路径，可进一步注入获取数据库信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2202.html
