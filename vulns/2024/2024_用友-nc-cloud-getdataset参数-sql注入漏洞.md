---
title: 用友 NC Cloud getDataSet参数 SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2024-04-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kP_Lvw-4mwITN7YGFxbZyUjDHt3s8u-OFpPyDzj7BMPUZVapMS9dRgHEG6ugD243QLfwcbdn4xd-GMpAZBePMxLR_Wk1cl1j6i-0
references:
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E7%B3%BB%E7%BB%9Fshow_download_content%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-getOtherData-agent-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3getStaffInfo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/spmonkey/p/18013576
- https://blog.csdn.net/mashiro_hibiki/article/details/144143635
- https://cloud.tencent.com/developer/article/2443510
- https://bbs.decoyit.com/thread-587-1-1.html
- https://www.ddpoc.com/DVB-2024-6461.html
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NCCloud%20FS%E6%96%87%E4%BB%B6%E7%AE%A1%E7%90%86SQL%E6%B3%A8%E5%85%A5.html
- https://disk.scan.cm/All_wiki/Qingy%E5%AE%89%E5%85%A8%E6%BC%8F%E6%B4%9E%E5%BA%9320210715/Web%E5%AE%89%E5%85%A8/%E7%94%A8%E5%8F%8B%20NC%20Cloud/%E7%94%A8%E5%8F%8BNC%20Cloud%20Sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/%E7%94%A8%E5%8F%8BNC%20Cloud%20Sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md?hash=zE0KEPGJ
- https://blog.csdn.net/qq_34780861/article/details/136922654
- https://www.cnblogs.com/pursue-security/p/17685151.html
- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTable-sqli.html
---

# 用友 NC Cloud getDataSet参数 SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kP_Lvw-4mwITN7YGFxbZyUjDHt3s8u-OFpPyDzj7BMPUZVapMS9dRgHEG6ugD243QLfwcbdn4xd-GMpAZBePMxLR_Wk1cl1j6i-0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2024-04-17
- **PoC 状态**：Not yet public

## 描述

用友-NC-Cloud系统getDataSet参数存在SQL注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E7%B3%BB%E7%BB%9Fshow_download_content%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-getOtherData-agent-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3getStaffInfo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/spmonkey/p/18013576
- https://blog.csdn.net/mashiro_hibiki/article/details/144143635
- https://cloud.tencent.com/developer/article/2443510
- https://bbs.decoyit.com/thread-587-1-1.html
- https://www.ddpoc.com/DVB-2024-6461.html
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NCCloud%20FS%E6%96%87%E4%BB%B6%E7%AE%A1%E7%90%86SQL%E6%B3%A8%E5%85%A5.html
- https://disk.scan.cm/All_wiki/Qingy%E5%AE%89%E5%85%A8%E6%BC%8F%E6%B4%9E%E5%BA%9320210715/Web%E5%AE%89%E5%85%A8/%E7%94%A8%E5%8F%8B%20NC%20Cloud/%E7%94%A8%E5%8F%8BNC%20Cloud%20Sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/%E7%94%A8%E5%8F%8BNC%20Cloud%20Sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md?hash=zE0KEPGJ
- https://blog.csdn.net/qq_34780861/article/details/136922654
- https://www.cnblogs.com/pursue-security/p/17685151.html
- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTable-sqli.html
