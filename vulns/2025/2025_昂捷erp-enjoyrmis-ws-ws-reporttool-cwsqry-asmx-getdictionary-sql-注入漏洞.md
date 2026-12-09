---
title: 昂捷ERP /EnjoyRMIS_WS/WS/ReportTool/cwsqry.asmx GetDictionary SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,AI
vendor: ''
product: 昂捷ERP
published: '2025-04-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EyDGDPqai2s2G6upolg_yZYoQ-Q_lsCte4TOcDrdJyTG2jsgt7SBB1wtm6EGpk6WGQZieBlBc5o8I2-mcJyjToWk_Iccc-CwEnateiVXrhew3SR7hvF0Yb5LxsZJv-Br1mtyPft7rqI
references:
- https://mrxn.net/jswz/enjoyrmis-ws-reporttool-cwsqry-stablename-sqli.html
- https://ddpoc.com/DVB-2025-9123.html
- https://cn-sec.com/archives/4014087.html
- https://github.com/Sec-Fork/POC-eeee/blob/main/wpoc/%E6%98%82%E6%8D%B7ERP/%E6%98%82%E6%8D%B7ERP%20WebService%E6%8E%A5%E5%8F%A3%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(QVD-2023-45071).md
- https://mrxn.net/record/202502
---

# 昂捷ERP /EnjoyRMIS_WS/WS/ReportTool/cwsqry.asmx GetDictionary SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EyDGDPqai2s2G6upolg_yZYoQ-Q_lsCte4TOcDrdJyTG2jsgt7SBB1wtm6EGpk6WGQZieBlBc5o8I2-mcJyjToWk_Iccc-CwEnateiVXrhew3SR7hvF0Yb5LxsZJv-Br1mtyPft7rqI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,AI
- **影响产品**：昂捷ERP
- **收录日期**：2025-04-01
- **PoC 状态**：Not yet public

## 描述

"Enjoyit ERP" 是一款企业资源规划（Enterprise Resource Planning，ERP）软件，旨在帮助企业管理各个部门和业务流程。该系统的 /EnjoyRMIS_WS/WS/ReportTool/cwsqry.asmx 接口存在SQL注入漏洞，攻击者可以通过该漏洞获取数据库中的敏感信息（如管理员后台密码、用户个人信息），甚至在高权限情况下向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/enjoyrmis-ws-reporttool-cwsqry-stablename-sqli.html
- https://ddpoc.com/DVB-2025-9123.html
- https://cn-sec.com/archives/4014087.html
- https://github.com/Sec-Fork/POC-eeee/blob/main/wpoc/%E6%98%82%E6%8D%B7ERP/%E6%98%82%E6%8D%B7ERP%20WebService%E6%8E%A5%E5%8F%A3%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(QVD-2023-45071).md
- https://mrxn.net/record/202502
