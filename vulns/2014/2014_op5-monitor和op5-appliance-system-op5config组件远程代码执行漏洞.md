---
title: OP5 Monitor和OP5 Appliance system-op5config组件远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: OP5 Monitor
published: '2014-01-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yatint1Jknr3NNEGvNzQ2Zbq_5vqzChUd2CjbzFHIjW7-6HQCBpz2C9QQEV6tACRZBOYT0J2eY9LuN40nWsLrThxILn9LIDpjRjiXs0ApiOpE0VjbTZAsYKrZ_ctn3g7AnOw9Ow
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2011-5524
- https://avd.aliyun.com/detail?id=AVD-2012-0262
- https://nvd.nist.gov/vuln/detail/CVE-2012-0262
- https://www.exploit-db.com/exploits/20760
- https://www.fortiguard.com/encyclopedia/ips/30797
- https://cxsecurity.com/cveproduct/23820/system_2d_op_35_config/
- https://advisories.checkpoint.com/defense/advisories/public/2013/cpai-2013-3481.html/
- https://www.ruijie.com.cn/cp/xw-cp-aq-ipswxbk/30797
---

# OP5 Monitor和OP5 Appliance system-op5config组件远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yatint1Jknr3NNEGvNzQ2Zbq_5vqzChUd2CjbzFHIjW7-6HQCBpz2C9QQEV6tACRZBOYT0J2eY9LuN40nWsLrThxILn9LIDpjRjiXs0ApiOpE0VjbTZAsYKrZ_ctn3g7AnOw9Ow) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：OP5 Monitor
- **收录日期**：2014-01-01
- **PoC 状态**：Not yet public

## 描述

OP5 Monitor和OP5 Appliance都是瑞典OP5公司的网络监控软件。system-op5config是其中的一个系统配置组件。OP5 Monitor和OP5 Appliance 5.5.3之前的版本中的system-op5config组件2.0.3之前的版本中的op5config/welcome页面中存在安全漏洞。远程攻击者可借助password参数中的shell元字符利用该漏洞执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2011-5524
- https://avd.aliyun.com/detail?id=AVD-2012-0262
- https://nvd.nist.gov/vuln/detail/CVE-2012-0262
- https://www.exploit-db.com/exploits/20760
- https://www.fortiguard.com/encyclopedia/ips/30797
- https://cxsecurity.com/cveproduct/23820/system_2d_op_35_config/
- https://advisories.checkpoint.com/defense/advisories/public/2013/cpai-2013-3481.html/
- https://www.ruijie.com.cn/cp/xw-cp-aq-ipswxbk/30797
