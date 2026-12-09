---
title: Cambium Networks Canopy /login.cgi 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: ''
product: Cambium Networks Canopy
published: '2026-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BRtID_R-lpv08yTWZcYQXm4N_s602533T9x6zoIOSRWMGrNKdqFHQdgm-mNFvPFB_5w76k9KIc49uRnYG3yLKsSkQ957elvn4vJXGWSxCZ8
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/default-logins/cambium-networks/cambium-networks-default-login.yaml
- https://community.cambiumnetworks.com/t/retreive-config-file-using-ftp/57657
- https://www.exploit-db.com/exploits/38776
- https://www.rapid7.com/blog/post/2017/12/19/r7-2017-25-cambium-epmp-and-cnpilot-multiple-vulnerabilities/
- https://cari.net/carisirt-defaulting-on-our-passwords-pt-2-attacker-friendly-security/
- https://www.cnblogs.com/Oran9e/p/8059360.html
---

# Cambium Networks Canopy /login.cgi 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BRtID_R-lpv08yTWZcYQXm4N_s602533T9x6zoIOSRWMGrNKdqFHQdgm-mNFvPFB_5w76k9KIc49uRnYG3yLKsSkQ957elvn4vJXGWSxCZ8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Cambium Networks Canopy
- **收录日期**：2026-04-30
- **PoC 状态**：Not yet public

## 描述

Cambium Networks Canopy（原名 Motorola Canopy）是 Cambium Networks 公司推出的无线宽带接入设备系列，主要为运营商、企业和政府用户提供点对点及点对多点的无线网络连接解决方案，广泛应用于农村宽带覆盖、企业园区互联、视频监控回传等场景。该产品采用5.7GHz频段，支持ADVANTAGE AP模式，具备高速数据传输和远程管理能力。Cambium Networks Canopy /login.cgi 接口存在默认口令漏洞，攻击者可使用默认凭据直接登录管理界面。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/runZeroInc/nuclei-templates/blob/main/http/default-logins/cambium-networks/cambium-networks-default-login.yaml
- https://community.cambiumnetworks.com/t/retreive-config-file-using-ftp/57657
- https://www.exploit-db.com/exploits/38776
- https://www.rapid7.com/blog/post/2017/12/19/r7-2017-25-cambium-epmp-and-cnpilot-multiple-vulnerabilities/
- https://cari.net/carisirt-defaulting-on-our-passwords-pt-2-attacker-friendly-security/
- https://www.cnblogs.com/Oran9e/p/8059360.html
