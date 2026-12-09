---
title: ZZCMS 注入漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: ZCMS
published: '2025-01-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/APkA7Z8OzkXXaJI_FiDlKsycFnHM1WSF0avztkUSN4Qgyqf8txKGL7ndJg
references:
- https://github.com/adysec/POC/blob/main/wpoc/zzcms/zzcms%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3index.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://developer.cloud.tencent.com/article/1042999
- https://stack.chaitin.com/vuldb/detail/18c85b35-8636-4b43-81d8-d6d30c46e0d8
- https://www.cnblogs.com/huweishen/p/18555054
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/zzcms/zzcms%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ad_list.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www1.szu.edu.cn/nc/view.asp?id=552
- https://avd.aliyun.com/detail?id=AVD-2024-52724
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-102062
- https://blog.csdn.net/qq_69432323/article/details/131890328
- https://pino-hd.github.io/2018/06/10/ZZCMSV8-2SQL%E6%B3%A8%E5%85%A5/
- https://www.sohu.com/a/245148678_354899
- https://www.wlaqsys.com/archives/category/cve/php%E6%BC%8F%E6%B4%9E/zzcms%E6%BC%8F%E6%B4%9E
- https://blog.csdn.net/chiza2596/article/details/130273534
- https://zone.ci/aliyun/ali_nvd/77656.html
- https://www.anquanke.com/post/id/156660
- https://avd.aliyun.com/detail?id=AVD-2025-0565
- https://cve.imfht.com/detail/CVE-2025-0565
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-43213
- https://www.ddpoc.com/DVB-2025-8736.html
---

# ZZCMS 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/APkA7Z8OzkXXaJI_FiDlKsycFnHM1WSF0avztkUSN4Qgyqf8txKGL7ndJg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：ZCMS
- **收录日期**：2025-01-21
- **PoC 状态**：Not yet public

## 描述

ZZCMS是中国ZZCMS团队的一套内容管理系统（CMS）。 ZZCMS存在注入漏洞，该漏洞源于/index.php页面的id参数包含一个SQL注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/zzcms/zzcms%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3index.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://developer.cloud.tencent.com/article/1042999
- https://stack.chaitin.com/vuldb/detail/18c85b35-8636-4b43-81d8-d6d30c46e0d8
- https://www.cnblogs.com/huweishen/p/18555054
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/zzcms/zzcms%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ad_list.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www1.szu.edu.cn/nc/view.asp?id=552
- https://avd.aliyun.com/detail?id=AVD-2024-52724
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-102062
- https://blog.csdn.net/qq_69432323/article/details/131890328
- https://pino-hd.github.io/2018/06/10/ZZCMSV8-2SQL%E6%B3%A8%E5%85%A5/
- https://www.sohu.com/a/245148678_354899
- https://www.wlaqsys.com/archives/category/cve/php%E6%BC%8F%E6%B4%9E/zzcms%E6%BC%8F%E6%B4%9E
- https://blog.csdn.net/chiza2596/article/details/130273534
- https://zone.ci/aliyun/ali_nvd/77656.html
- https://www.anquanke.com/post/id/156660
- https://avd.aliyun.com/detail?id=AVD-2025-0565
- https://cve.imfht.com/detail/CVE-2025-0565
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-43213
- https://www.ddpoc.com/DVB-2025-8736.html
