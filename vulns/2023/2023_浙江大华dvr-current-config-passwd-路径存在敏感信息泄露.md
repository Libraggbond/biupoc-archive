---
title: 浙江大华DVR /current_config/passwd 路径存在敏感信息泄露
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: 大华
product: 浙江大华
published: '2023-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HWdXEFD31Huyh4lSwokq5obmVQrFOzOc85eHuWWPc1OYG9kLrtCYfdG9IqbQjcXUG-zUljZdr7s9urrfhIquCuUP-0W5dB2-pYKQB6vMTUNcT69OTl6AvRS4hJe6VS6y
references:
- https://cloud.tencent.com/developer/article/1144902
- https://github.com/projectdiscovery/nuclei-templates/issues/5639
- https://vulners.com/nuclei/NUCLEI:CVE-2017-7925
- https://github.com/mcw0/PoC/blob/master/dahua-backdoor-PoC.py
- https://ipvm.com/reports/hack-dahua-recorders
- https://medium.com/iotsploit/dahua-vulnerability-b1f0801604a1
- https://www.depthsecurity.com/blog/dahua-dvr-authentication-bypass-cve-2013-6117/
- https://nvd.nist.gov/vuln/detail/CVE-2017-7925
- https://gist.github.com/jm33-m0/942cde8f39354a211aa5fc01565403c5
- https://ipcamtalk.com/threads/dahua-starlight-ipc-hdw5231rn-z-not-working.19758/page-7
---

# 浙江大华DVR /current_config/passwd 路径存在敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HWdXEFD31Huyh4lSwokq5obmVQrFOzOc85eHuWWPc1OYG9kLrtCYfdG9IqbQjcXUG-zUljZdr7s9urrfhIquCuUP-0W5dB2-pYKQB6vMTUNcT69OTl6AvRS4hJe6VS6y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：浙江大华
- **收录日期**：2023-03-21
- **PoC 状态**：Not yet public

## 描述

大华DVR数字硬盘录像机是集图像处理技术、网络技术、存储技术、智能化技术和结构技术等于一体的监控存储设备，大华DVR存在敏感信息泄露漏洞 无需登录即可读取帐户配置文件里面存在的用户名和密码hash，登陆并控制摄像头。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cloud.tencent.com/developer/article/1144902
- https://github.com/projectdiscovery/nuclei-templates/issues/5639
- https://vulners.com/nuclei/NUCLEI:CVE-2017-7925
- https://github.com/mcw0/PoC/blob/master/dahua-backdoor-PoC.py
- https://ipvm.com/reports/hack-dahua-recorders
- https://medium.com/iotsploit/dahua-vulnerability-b1f0801604a1
- https://www.depthsecurity.com/blog/dahua-dvr-authentication-bypass-cve-2013-6117/
- https://nvd.nist.gov/vuln/detail/CVE-2017-7925
- https://gist.github.com/jm33-m0/942cde8f39354a211aa5fc01565403c5
- https://ipcamtalk.com/threads/dahua-starlight-ipc-hdw5231rn-z-not-working.19758/page-7
