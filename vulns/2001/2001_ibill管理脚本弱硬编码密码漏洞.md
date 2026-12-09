---
title: iBill管理脚本弱硬编码密码漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: iBill管理脚本
published: '2001-12-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8ypuUQJ0A__OlwBPDPq1vs424XrYATGxZkF5zY5zx70vyR0bS0h0Job3q_AjrX9YNYMn2qsx0MHQFF_YbS9hx1pu6Iw
references:
- https://cve.imfht.com/detail/CVE-2001-0839
- https://nvd.nist.gov/vuln/detail/CVE-2001-0839
- https://www.exploit-db.com/exploits/21129
- https://cve.imfht.com/detail/CVE-2001-0839?lang=en
---

# iBill管理脚本弱硬编码密码漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8ypuUQJ0A__OlwBPDPq1vs424XrYATGxZkF5zY5zx70vyR0bS0h0Job3q_AjrX9YNYMn2qsx0MHQFF_YbS9hx1pu6Iw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：iBill管理脚本
- **收录日期**：2001-12-06
- **PoC 状态**：Not yet public

## 描述

iBill密码管理系统的ibillpm.pl会生成基于client's MASTER_ACCOUNT的弱密码，远程攻击者可以通过蛮力攻击进行密码猜测，从而修改.htpasswd文件的账户信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2001-0839
- https://nvd.nist.gov/vuln/detail/CVE-2001-0839
- https://www.exploit-db.com/exploits/21129
- https://cve.imfht.com/detail/CVE-2001-0839?lang=en
