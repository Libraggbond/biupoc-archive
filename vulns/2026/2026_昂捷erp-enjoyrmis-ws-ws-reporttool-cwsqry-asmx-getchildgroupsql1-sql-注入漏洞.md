---
title: 昂捷ERP /EnjoyRMIS_WS/WS/ReportTool/cwsqry.asmx GetChildGroupSql1 SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 昂捷ERP
published: '2026-05-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9M_2-0k9M7B3bGk6Va8TGjIa2oVGgAAkpLx1RptAP6YTnxzA3SXhlCfu2WDKsY9zGTyk5CGYe17I_8hWI1om9ws1nuXfBnufTP965RSKn1wfoGSEjcbcUcUCEtJeGMGaC-EW53sKqc4JsO7d
references:
- https://mrxn.net/jswz/enjoyrmis-ws-reporttool-cwsqry-stablename-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%98%82%E6%8D%B7ERP/%E6%98%82%E6%8D%B7ERP%20WebService%E6%8E%A5%E5%8F%A3%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(QVD-2023-45071).md
- https://www.ctfiot.com/146868.html
- https://mrxn.net/jswz/enjoyrmis-ws-pos-cwsoa-sId-sqli.html
- https://cn-sec.com/archives/2235279.html
---

# 昂捷ERP /EnjoyRMIS_WS/WS/ReportTool/cwsqry.asmx GetChildGroupSql1 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9M_2-0k9M7B3bGk6Va8TGjIa2oVGgAAkpLx1RptAP6YTnxzA3SXhlCfu2WDKsY9zGTyk5CGYe17I_8hWI1om9ws1nuXfBnufTP965RSKn1wfoGSEjcbcUcUCEtJeGMGaC-EW53sKqc4JsO7d) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：昂捷ERP
- **收录日期**：2026-05-29
- **PoC 状态**：Not yet public

## 描述

昂捷ERP（EnjoyRMIS）是深圳市昂捷信息技术股份有限公司推出的一款面向零售、快消、服装等行业的企业资源计划管理系统。该系统涵盖供应链管理、门店管理、财务管理、仓储管理等核心业务模块，广泛应用于连锁零售、品牌服装、快速消费品等行业，帮助企业实现数字化运营管理。昂捷ERP /EnjoyRMIS_WS/WS/ReportTool/cwsqry.asmx 接口存在 SQL 注入漏洞，攻击者可获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/enjoyrmis-ws-reporttool-cwsqry-stablename-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%98%82%E6%8D%B7ERP/%E6%98%82%E6%8D%B7ERP%20WebService%E6%8E%A5%E5%8F%A3%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(QVD-2023-45071).md
- https://www.ctfiot.com/146868.html
- https://mrxn.net/jswz/enjoyrmis-ws-pos-cwsoa-sId-sqli.html
- https://cn-sec.com/archives/2235279.html
