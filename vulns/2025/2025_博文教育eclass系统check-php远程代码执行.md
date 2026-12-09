---
title: 博文教育eClass系统check.php远程代码执行
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: eClass
published: '2025-06-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/y5fkxXFWTIbGQYh6pISxaRhyLl-V0sDksch2scgBMXJumSRE8L2Z8SsPWEp9gf1eJz_xV_sN1o7eMLIQrIWu_ucTNVlGsynWzepx0Nqm
references:
- https://ddpoc.com/DVB-2025-9356.html
- https://zeroday.hitcon.org/vulnerability/ZD-2019-00584
- https://www.twcert.org.tw/tw/cp-132-3387-abe8c-1.html
- https://www.twcert.org.tw/newepaper/cp-151-3384-78b1a-3.html
- https://www.twcert.org.tw/tw/cp-132-3384-78b1a-1.html
---

# 博文教育eClass系统check.php远程代码执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/y5fkxXFWTIbGQYh6pISxaRhyLl-V0sDksch2scgBMXJumSRE8L2Z8SsPWEp9gf1eJz_xV_sN1o7eMLIQrIWu_ucTNVlGsynWzepx0Nqm) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：eClass
- **收录日期**：2025-06-11
- **PoC 状态**：Not yet public

## 描述

博文教育 BroadLearningeClass是中国香港博文教育公司的一套电子教学解决方案。该系统check.php页面的configName参数存在漏洞，攻击者可利用此漏洞执行任意系统命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-9356.html
- https://zeroday.hitcon.org/vulnerability/ZD-2019-00584
- https://www.twcert.org.tw/tw/cp-132-3387-abe8c-1.html
- https://www.twcert.org.tw/newepaper/cp-151-3384-78b1a-3.html
- https://www.twcert.org.tw/tw/cp-132-3384-78b1a-1.html
