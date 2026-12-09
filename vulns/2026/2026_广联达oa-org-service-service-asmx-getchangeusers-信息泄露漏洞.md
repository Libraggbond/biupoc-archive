---
title: 广联达OA /Org/service/Service.asmx/GetChangeUsers 信息泄露漏洞
cve: ''
severity: 中危
type: 信息泄露
vendor: 广联达
product: 广联达OA
published: '2026-06-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/p6rug_fJeLFuthWz7phg8rQRJDJuJBuuf0Tdwp8nqZMSCZpeTbZYhlhuLb-aMZ_TTodVEzgA6Vam3QSZVSR8KGINavP64oAiVzeGR0TkzMUjjgJ_RvZbZ5LnYT0
references:
- https://gobysec.net/updates#
---

# 广联达OA /Org/service/Service.asmx/GetChangeUsers 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/p6rug_fJeLFuthWz7phg8rQRJDJuJBuuf0Tdwp8nqZMSCZpeTbZYhlhuLb-aMZ_TTodVEzgA6Vam3QSZVSR8KGINavP64oAiVzeGR0TkzMUjjgJ_RvZbZ5LnYT0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄露
- **影响产品**：广联达OA
- **收录日期**：2026-06-18
- **PoC 状态**：Not yet public

## 描述

广联达OA是广联达科技股份有限公司推出的一款面向建筑企业的办公自动化系统，提供流程管理、文档管理、会议管理、人事管理、财务管理等核心功能模块，支持多组织架构、多维度协同办公，广泛应用于建筑行业、工程承包商、设计院所等企业的数字化办公场景。广联达OA /Org/service/Service.asmx/GetChangeUsers 接口存在信息泄露漏洞，未经身份验证的攻击者可通过该接口获取系统用户敏感信息，包括用户ID、姓名、用户名、性别、职位等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
