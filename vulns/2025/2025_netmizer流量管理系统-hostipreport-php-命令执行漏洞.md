---
title: Netmizer流量管理系统 hostipreport.php 命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: Netmizer
published: '2025-03-31 17:55:43'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QvpXA2sHFaFMkp_Ord5m9bJnfe1t9Q1IXq63p1QIGptwyJhovlfHynL3uEQcrt5kUjsTgAdDXKGvlZ5vEAiycOX3cGaGu7ojLJj2aWO8OM_G5mIN4oTwvB4
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/NetMizer/NetMizer%E6%97%A5%E5%BF%97%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fhostipreport%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8RCE%E6%BC%8F%E6%B4%9E.md
- https://sxksec.cn/2025/05/08/lou-dong-zhi-shi-ku/netmizer-ri-zhi-guan-li-xi-tong-hostipreport-jie-kou-cun-zai-rce-lou-dong/
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
---

# Netmizer流量管理系统 hostipreport.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QvpXA2sHFaFMkp_Ord5m9bJnfe1t9Q1IXq63p1QIGptwyJhovlfHynL3uEQcrt5kUjsTgAdDXKGvlZ5vEAiycOX3cGaGu7ojLJj2aWO8OM_G5mIN4oTwvB4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Netmizer
- **收录日期**：2025-03-31 17:55:43
- **PoC 状态**：Not yet public

## 描述

命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/NetMizer/NetMizer%E6%97%A5%E5%BF%97%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fhostipreport%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8RCE%E6%BC%8F%E6%B4%9E.md
- https://sxksec.cn/2025/05/08/lou-dong-zhi-shi-ku/netmizer-ri-zhi-guan-li-xi-tong-hostipreport-jie-kou-cun-zai-rce-lou-dong/
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
