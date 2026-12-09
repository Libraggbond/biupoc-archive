---
title: 用友智石开PLM MessageService/query 信息泄露漏洞
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: 用友
product: 用友智石开PLM
published: '2024-05-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nWhILNpfB6YY6rMM-kcMepU5B7fQ_yBHlQa5BxYzxIXONBZDOfsxVOf1QZPf6fo2BdaoBcOEskbBrs-xNw7LtrmWxpGDlAo_H11bcq7RAMuo4iUw9w
references:
- https://github.com/AboSteam/POPC/blob/main/%E7%94%A8%E5%8F%8B%E6%99%BA%E7%9F%B3%E5%BC%80PLM-getWorkGroups%E5%AD%98%E5%9C%A8%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7171.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%99%BA%E7%9F%B3%E5%BC%80PLM-getWorkGroups%E5%AD%98%E5%9C%A8%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
- https://github.com/zan8in/wy876-POC
- https://github.com/0day404/HV-2024-POC/blob/main/%E7%94%A8%E5%8F%8B%E6%99%BA%E7%9F%B3%E5%BC%80PLM-getWorkGroups%E5%AD%98%E5%9C%A8%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 用友智石开PLM MessageService/query 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nWhILNpfB6YY6rMM-kcMepU5B7fQ_yBHlQa5BxYzxIXONBZDOfsxVOf1QZPf6fo2BdaoBcOEskbBrs-xNw7LtrmWxpGDlAo_H11bcq7RAMuo4iUw9w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：用友智石开PLM
- **收录日期**：2024-05-28
- **PoC 状态**：Not yet public

## 描述

用友智石开PLM MessageService中query方法存在信息泄露漏洞，攻击者可通过该漏洞获取管理员及用户密码等敏感信息。敏感信息泄露漏洞是指由于系统或应用程序的安全措施不足，导致敏感信息（如用户数据、系统配置、内部通信等）被未授权的第三方获取。这种漏洞可能由于不当的配置、缺乏访问控制、不安全的数据处理和传输等原因造成。攻击者可能利用泄露的信息进行进一步的攻击，如身份盗窃、欺诈、数据篡改等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/AboSteam/POPC/blob/main/%E7%94%A8%E5%8F%8B%E6%99%BA%E7%9F%B3%E5%BC%80PLM-getWorkGroups%E5%AD%98%E5%9C%A8%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7171.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%99%BA%E7%9F%B3%E5%BC%80PLM-getWorkGroups%E5%AD%98%E5%9C%A8%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
- https://github.com/zan8in/wy876-POC
- https://github.com/0day404/HV-2024-POC/blob/main/%E7%94%A8%E5%8F%8B%E6%99%BA%E7%9F%B3%E5%BC%80PLM-getWorkGroups%E5%AD%98%E5%9C%A8%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/1932214870562047555
