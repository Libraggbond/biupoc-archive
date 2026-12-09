---
title: OpenPLC V3存在默认账号密码
cve: ''
severity: 高危
type: 弱口令
vendor: ''
product: OpenPLC V3
published: '2025-08-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/60xBu-LrTXTmVwX3-ASo7ecMT7isxm0UZZfJkZYRWPExlSc-D5p0y0kL0dFlSeXE5XRZ0umeXu_kpk1yuQ
references:
- https://plcprogramming.io/openplc/troubleshooting
- https://openplc.discussion.community/post/cannot-login-with-login-password-11874352
- https://github.com/openplcproject/openplcproject.github.io/blob/master/runtime/windows/index.md
- https://openplcproject.github.io/runtime/raspberry-pi/
- https://www.ddpoc.com/DVB-2025-10014.html
- https://github.com/machevalia/OpenPLC-CVE-2021-31630-RCE
- https://eci.intel.com/docs/3.3/components/openplc.html
- https://doc-en.rvspace.org/VisionFive2/PDF/VisionFive2_OpenPLC.pdf
- https://alhasawi.medium.com/ot-lab-hacking-openplc-c60c79c226ae
- https://dave.umry.sh/posts/openplc/
---

# OpenPLC V3存在默认账号密码

> 数据来源：[BiuPoC](https://poc.biu.life/ti/60xBu-LrTXTmVwX3-ASo7ecMT7isxm0UZZfJkZYRWPExlSc-D5p0y0kL0dFlSeXE5XRZ0umeXu_kpk1yuQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：OpenPLC V3
- **收录日期**：2025-08-25
- **PoC 状态**：Not yet public

## 描述

OpenPLC V3存在默认账号密码，攻击者可以直接登录后台查看敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://plcprogramming.io/openplc/troubleshooting
- https://openplc.discussion.community/post/cannot-login-with-login-password-11874352
- https://github.com/openplcproject/openplcproject.github.io/blob/master/runtime/windows/index.md
- https://openplcproject.github.io/runtime/raspberry-pi/
- https://www.ddpoc.com/DVB-2025-10014.html
- https://github.com/machevalia/OpenPLC-CVE-2021-31630-RCE
- https://eci.intel.com/docs/3.3/components/openplc.html
- https://doc-en.rvspace.org/VisionFive2/PDF/VisionFive2_OpenPLC.pdf
- https://alhasawi.medium.com/ot-lab-hacking-openplc-c60c79c226ae
- https://dave.umry.sh/posts/openplc/
