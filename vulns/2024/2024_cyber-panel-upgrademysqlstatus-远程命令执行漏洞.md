---
title: Cyber Panel upgrademysqlstatus 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: Panel
published: '2024-10-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5hlzgMevZ-9eFABxaSeTvOxfIgw_zEBiRyTAy9pcVx4Wlfdv0oiCsV6bYQ8fSIAea2I4AWqRjV1JoxcQhMOeBOBnbuGdP8U4xXaqTn6jDBWVyg
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/cyberpanel/cyberpanel%E6%9C%AA%E6%8E%88%E6%9D%83%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.secrss.com/articles/71753
- https://furina.org.cn/2024/11/02/cyberpanel-2-3-6-rce/
- https://www.leadsec.com.cn/News_detail/139.html
- https://avd.aliyun.com/detail?id=AVD-2024-1757649
- https://bbs.chaitin.cn/topic/2974
- https://xxhc.shengda.edu.cn/info/1032/1158.htm
- https://blog.csdn.net/qq_37865996/article/details/143472992
- https://www.lmboke.com/archives/cve-2024-51567-rcelou-dong
- https://www.ddpoc.com/DVB-2024-8378.html
- https://zhuanlan.zhihu.com/p/3836777779
- https://nvd.nist.gov/vuln/detail/CVE-2024-51567
- https://www.venustech.com.cn/new_type/aqtg/20241029/27992.html
- https://cn-sec.com/archives/3349134.html
- https://www.anquanke.com/post/id/301384
- https://www.sangfor.com/farsight-labs-threat-intelligence/cybersecurity/cyberpanel-upgrademysqlstatus-command-injection
- https://www.aqtd.com/nd.jsp?id=7708
- https://www.lwd3699.com/anquan/2562.html
- https://censys.com/advisory/cve-2024-51567/
- https://www.tenable.com/plugins/nessus/267930
- https://blog.ostorlab.co/0-click-pre-auth-root-rce-vulnerability-in-cyberpanel.html
- https://vulners.com/packetstorm/PACKETSTORM:189771
- https://github.com/ajayalf/CVE-2024-51567
- https://my.saintcorporation.com/cgi-bin/exploit_info/cyberpanel_upgrademysqlstatus
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:CTS:CYBERPANEL-MSQL-RCE.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2024/CVE-2024-51567.yaml
- https://stack.watch/product/cyberpanel/cyberpanel/
---

# Cyber Panel upgrademysqlstatus 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5hlzgMevZ-9eFABxaSeTvOxfIgw_zEBiRyTAy9pcVx4Wlfdv0oiCsV6bYQ8fSIAea2I4AWqRjV1JoxcQhMOeBOBnbuGdP8U4xXaqTn6jDBWVyg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Panel
- **收录日期**：2024-10-28
- **PoC 状态**：Not yet public

## 描述

CyberPanel是一个开源的Web控制面板，它提供了一个用户友好的界面，用于管理网站、电子邮件、数据库、FTP账户等。CyberPanel旨在简化网站管理任务，使非技术用户也能轻松管理自己的在线资源。该漏洞源于upgrademysqlstatus接口未做身份验证和参数过滤，未授权的攻击者可以通过此接口执行任意命令获取服务器权限，从而造成数据泄露、服务器被接管等严重的后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/cyberpanel/cyberpanel%E6%9C%AA%E6%8E%88%E6%9D%83%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.secrss.com/articles/71753
- https://furina.org.cn/2024/11/02/cyberpanel-2-3-6-rce/
- https://www.leadsec.com.cn/News_detail/139.html
- https://avd.aliyun.com/detail?id=AVD-2024-1757649
- https://bbs.chaitin.cn/topic/2974
- https://xxhc.shengda.edu.cn/info/1032/1158.htm
- https://blog.csdn.net/qq_37865996/article/details/143472992
- https://www.lmboke.com/archives/cve-2024-51567-rcelou-dong
- https://www.ddpoc.com/DVB-2024-8378.html
- https://zhuanlan.zhihu.com/p/3836777779
- https://nvd.nist.gov/vuln/detail/CVE-2024-51567
- https://www.venustech.com.cn/new_type/aqtg/20241029/27992.html
- https://cn-sec.com/archives/3349134.html
- https://www.anquanke.com/post/id/301384
- https://www.sangfor.com/farsight-labs-threat-intelligence/cybersecurity/cyberpanel-upgrademysqlstatus-command-injection
- https://www.aqtd.com/nd.jsp?id=7708
- https://www.lwd3699.com/anquan/2562.html
- https://censys.com/advisory/cve-2024-51567/
- https://www.tenable.com/plugins/nessus/267930
- https://blog.ostorlab.co/0-click-pre-auth-root-rce-vulnerability-in-cyberpanel.html
- https://vulners.com/packetstorm/PACKETSTORM:189771
- https://github.com/ajayalf/CVE-2024-51567
- https://my.saintcorporation.com/cgi-bin/exploit_info/cyberpanel_upgrademysqlstatus
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:CTS:CYBERPANEL-MSQL-RCE.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2024/CVE-2024-51567.yaml
- https://stack.watch/product/cyberpanel/cyberpanel/
