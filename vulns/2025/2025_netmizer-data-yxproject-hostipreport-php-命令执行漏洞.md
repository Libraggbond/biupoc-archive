---
title: NetMizer /data/yxproject/hostipreport.php 命令执行漏洞
cve: ''
severity: 高危
type: AI,命令执行
vendor: ''
product: NetMizer
published: '2025-04-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FWhGxkDmAEXazHWbdC00wgeY8HpTCKYszi9xv7KhMEgNrRTwp75iYL4fEqyJFhuG-f0DupRmEhe6VEASjHftYaikdMwMcVyVlds933Ci9AE0H2Tx1VWb
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/NetMizer/NetMizer%E6%97%A5%E5%BF%97%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fhostipreport%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8RCE%E6%BC%8F%E6%B4%9E.md
- https://sxksec.cn/2025/05/08/lou-dong-zhi-shi-ku/netmizer-ri-zhi-guan-li-xi-tong-hostipreport-jie-kou-cun-zai-rce-lou-dong/
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
---

# NetMizer /data/yxproject/hostipreport.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FWhGxkDmAEXazHWbdC00wgeY8HpTCKYszi9xv7KhMEgNrRTwp75iYL4fEqyJFhuG-f0DupRmEhe6VEASjHftYaikdMwMcVyVlds933Ci9AE0H2Tx1VWb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：AI,命令执行
- **影响产品**：NetMizer
- **收录日期**：2025-04-01
- **PoC 状态**：Not yet public

## 描述

NetMizer 日志管理系统存在命令执行漏洞，攻击者可以通过构造恶意请求在受影响的系统上执行任意命令，可能导致敏感信息泄露、系统被完全控制等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/NetMizer/NetMizer%E6%97%A5%E5%BF%97%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fhostipreport%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8RCE%E6%BC%8F%E6%B4%9E.md
- https://sxksec.cn/2025/05/08/lou-dong-zhi-shi-ku/netmizer-ri-zhi-guan-li-xi-tong-hostipreport-jie-kou-cun-zai-rce-lou-dong/
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
