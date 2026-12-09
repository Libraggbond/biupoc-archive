---
title: Apache OFBiz ProgramExport目录遍历致远程代码执行漏洞
cve: ''
severity: 高危
type: 路径遍历
vendor: apache
product: Apache OFBiz
published: '2024-05-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ahKKaV_YdxterNKBLjWLUeAoz4d8LUc45-0xBJyj_wlDOys-rZvIbL5iDaVvZqVQS4iIiLDIeqcfEYjQZW89VNhfGTG93ZfHyAuW0NTS-MKOPdN38RG2-TonwPE
references:
- https://stack.chaitin.com/vuldb/detail/b574b4ef-8da9-4602-b105-9cfd7a95b903
---

# Apache OFBiz ProgramExport目录遍历致远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ahKKaV_YdxterNKBLjWLUeAoz4d8LUc45-0xBJyj_wlDOys-rZvIbL5iDaVvZqVQS4iIiLDIeqcfEYjQZW89VNhfGTG93ZfHyAuW0NTS-MKOPdN38RG2-TonwPE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：路径遍历
- **影响产品**：Apache OFBiz
- **收录日期**：2024-05-09
- **PoC 状态**：Not yet public

## 描述

Apache OFBiz 是一个开源的企业资源计划系统，OFBiz支持运行Groovy代码用于编程导出数据。在18.12.13之前的版本中，ControlFilter类针对URL路径限制不当，攻击者可通过/..;/形式的URL绕过权限控制访问后台/webtools/control/ProgramExport接口，进而利用编程导出功能，通过执行Groovy代码获取机器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/b574b4ef-8da9-4602-b105-9cfd7a95b903
