---
title: vBulletin远程命令执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: vbulletin
product: vBulletin
published: '2015-11-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-Z0BjGTenrHFYBB3YwvCAKph7gvEFH-b7EsxxC0UhZptaou2j_A5zoeeorBWKnFzWX8jF9LwGrSbIOQ0
references:
- https://github.com/jas502n/CVE-2019-16759
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/vBulletin/%EF%BC%88CVE-2019-16759%EF%BC%89vBulletin%205.x%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://nosec.org/m/share/4557.html
- https://avd.aliyun.com/product?prod=vbulletin
- https://blog.nsfocus.net/vbulletin-5-rce-vulnerability/
- https://zhuanlan.zhihu.com/p/32183957
- https://www.secrss.com/articles/13954
- https://www.ddpoc.com/DVB-2021-2097.html
- http://nic.cqrk.edu.cn/2020_08/11_11/content-16141.html
- https://stack.chaitin.com/vuldb/detail/a41dbdac-678e-40bb-ab45-0e608713cf21
- https://blog.csdn.net/WangsuSecurity/article/details/134698601
- https://disk.scan.cm/All_wiki/yougar0.github.io%28%E5%9F%BA%E4%BA%8E%E9%9B%B6%E7%BB%84%E5%85%AC%E5%BC%80%E6%BC%8F%E6%B4%9E%E5%BA%93%20%2B%20PeiQi%E6%96%87%E5%BA%93%E7%9A%84%E4%B8%80%E4%BA%9B%E6%BC%8F%E6%B4%9E%29-10715/Web%E5%AE%89%E5%85%A8/vBulletin/%EF%BC%88CVE-2015-7808%EF%BC%89VBulletin%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md?hash=zE0KEPGJ
- https://www.anquanke.com/post/id/146416
- https://www.ichunqiu.com/course/60507
- https://www.cnvd.org.cn/patchInfo/show/184465
- https://unit42.paloaltonetworks.com/cve-2020-17496/
- https://www.sentinelone.com/blog/vbulletin-cve-2023-25135/
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=34160
- https://www.secpod.com/blog/vbulletin-remote-code-execution-vulnerability-cve-2019-16759/
- https://nvd.nist.gov/vuln/detail/cve-2019-16759
- https://nvd.nist.gov/vuln/detail/cve-2020-17496
- https://nvd.nist.gov/vuln/detail/cve-2023-25135
- https://nvd.nist.gov/vuln/detail/cve-2025-48827
- https://nvd.nist.gov/vuln/detail/cve-2025-48828
- https://app.opencve.io/cve/?vendor=vbulletin&product=vbulletin&page=1
- https://www.anquanfuwu.net/article/detail/68382e1a14037f0e4935dedf
---

# vBulletin远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-Z0BjGTenrHFYBB3YwvCAKph7gvEFH-b7EsxxC0UhZptaou2j_A5zoeeorBWKnFzWX8jF9LwGrSbIOQ0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：vBulletin
- **收录日期**：2015-11-25
- **PoC 状态**：Not yet public

## 描述

vBulletin是美国Internet Brands和vBulletin Solutions公司共同开发的一款开源的商业Web论坛程序。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/jas502n/CVE-2019-16759
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/vBulletin/%EF%BC%88CVE-2019-16759%EF%BC%89vBulletin%205.x%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://nosec.org/m/share/4557.html
- https://avd.aliyun.com/product?prod=vbulletin
- https://blog.nsfocus.net/vbulletin-5-rce-vulnerability/
- https://zhuanlan.zhihu.com/p/32183957
- https://www.secrss.com/articles/13954
- https://www.ddpoc.com/DVB-2021-2097.html
- http://nic.cqrk.edu.cn/2020_08/11_11/content-16141.html
- https://stack.chaitin.com/vuldb/detail/a41dbdac-678e-40bb-ab45-0e608713cf21
- https://blog.csdn.net/WangsuSecurity/article/details/134698601
- https://disk.scan.cm/All_wiki/yougar0.github.io%28%E5%9F%BA%E4%BA%8E%E9%9B%B6%E7%BB%84%E5%85%AC%E5%BC%80%E6%BC%8F%E6%B4%9E%E5%BA%93%20%2B%20PeiQi%E6%96%87%E5%BA%93%E7%9A%84%E4%B8%80%E4%BA%9B%E6%BC%8F%E6%B4%9E%29-10715/Web%E5%AE%89%E5%85%A8/vBulletin/%EF%BC%88CVE-2015-7808%EF%BC%89VBulletin%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md?hash=zE0KEPGJ
- https://www.anquanke.com/post/id/146416
- https://www.ichunqiu.com/course/60507
- https://www.cnvd.org.cn/patchInfo/show/184465
- https://unit42.paloaltonetworks.com/cve-2020-17496/
- https://www.sentinelone.com/blog/vbulletin-cve-2023-25135/
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=34160
- https://www.secpod.com/blog/vbulletin-remote-code-execution-vulnerability-cve-2019-16759/
- https://nvd.nist.gov/vuln/detail/cve-2019-16759
- https://nvd.nist.gov/vuln/detail/cve-2020-17496
- https://nvd.nist.gov/vuln/detail/cve-2023-25135
- https://nvd.nist.gov/vuln/detail/cve-2025-48827
- https://nvd.nist.gov/vuln/detail/cve-2025-48828
- https://app.opencve.io/cve/?vendor=vbulletin&product=vbulletin&page=1
- https://www.anquanfuwu.net/article/detail/68382e1a14037f0e4935dedf
