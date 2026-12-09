---
title: 中兴WLAN无线接入控制器getChannelByCountryCode.php-注入
cve: ''
severity: 高危
type: SQL注入
vendor: 中兴
product: 中兴WLAN无线 接入 控制器
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2bg9v3eY98m_6rf_xVm24vHr9ksKvnHAUoEDVD9H5MuEId8zxLzUkeacIwYtIl-q62GHOc9JXFf9rYH_5MWkrcOFcICtbqTq_sayqm5ERg8HsM1kRAeLQ4s
references:
- https://www.ddpoc.com/DVB-2021-1832.html
---

# 中兴WLAN无线接入控制器getChannelByCountryCode.php-注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2bg9v3eY98m_6rf_xVm24vHr9ksKvnHAUoEDVD9H5MuEId8zxLzUkeacIwYtIl-q62GHOc9JXFf9rYH_5MWkrcOFcICtbqTq_sayqm5ERg8HsM1kRAeLQ4s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：中兴WLAN无线 接入 控制器
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】中兴WLAN无线控制器 【漏洞描述】中兴WLAN无线控制器的/apgroup/getChannelByCountryCode.php文件CountryCode参数存在sql注入，可造成信息数据泄露，攻击者可利用该漏洞执行SQL指令，甚至入侵服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1832.html
