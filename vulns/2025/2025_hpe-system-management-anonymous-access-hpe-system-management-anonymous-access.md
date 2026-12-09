---
title: 'hpe-system-management-anonymous-access: HPE System Management Anonymous Access'
cve: ''
severity: 低危
type: ''
vendor: ''
product: HPE System Management Anonymous Access
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/hpe-system-management-anonymous.yaml
biupoc_url: https://poc.biu.life/ti/LGEkp5xncqqzuDGzrlWhHZ9Rjfj2jcn5A5BNFH0wdQEpQEQAoNzNOSENfWwE8Ez8D9wSCnC0AIYctcFa4xE6Y7xZj_cm0h--Yzn-RH8kNkJoh-Q
references:
- https://github.com/securitytest3r/nuclei_templates_work/blob/main/hpe-system-management-anonymous.yaml
- https://support.hpe.com/hpesc/public/docDisplay?docId=c03783952&docLocale=en_US
- https://community.hpe.com/t5/server-management-systems/hp-system-management-homepage-and-ssl-server-allows-anonymous/td-p/6256369
- https://www.rapid7.com/db/modules/exploit/linux/http/hp_system_management/
- https://www.exploit-db.com/exploits/24937
- https://support.hpe.com/hpesc/public/docDisplay?docId=a00026171en_us&page=GUID-243AF2E9-7137-4421-8966-BBD8386CB9D8.html&docLocale=en_US
- https://support.hpe.com/hpesc/public/docDisplay?docId=c03518521&docLocale=en_US
- https://www.brentozar.com/archive/2013/08/how-to-use-hp-system-management-homepage/
- https://www.exploit-db.com/exploits/26420
- https://serverfault.com/questions/892728/how-can-i-get-the-hp-system-management-homepage-to-display-more-than-no-items
- https://buy.hpe.com/us/en/software/infrastructure-management-software/insight-foundation-software/hpe-system-management-homepage-software/p/344313
- https://support.hpe.com/connect/s/softwaredetails?language=en_US&collectionId=MTX-UNITY_C8692
- https://support.hpe.com/connect/s/softwaredetails?language=en_US&collectionId=MTX-efbcca27fdf94714
---

# hpe-system-management-anonymous-access: HPE System Management Anonymous Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LGEkp5xncqqzuDGzrlWhHZ9Rjfj2jcn5A5BNFH0wdQEpQEQAoNzNOSENfWwE8Ez8D9wSCnC0AIYctcFa4xE6Y7xZj_cm0h--Yzn-RH8kNkJoh-Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：HPE System Management Anonymous Access
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

HPE system management anonymous access is enabled.

## PoC

```yaml
id: hpe-system-management-anonymous-access

info:
  name: HPE System Management Anonymous Access
  author: divya_mudgal
  severity: low
  description: HPE system management anonymous access is enabled.
  metadata:
    max-request: 1
  tags: hp,unauth,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/chpstrt.php?chppath=Home"

    matchers-condition: and
    matchers:
      - type: word
        condition: and
        words:
          - "username = \"hpsmh_anonymous\";"
          - "var host_addr = '"
          - "var ip_addr   = '"
# digest: 4a0a004730450220015fa3d0210ecdf0a7f93341825b39732b7216cee5c8a67b78f143c26f52844d022100fd07b599bfd3d8730ab776f113dd016971be69c0a054cdb7d63c52aafd39e566:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_hpe-system-management-anonymous-access-hpe-system-management-anonymous-access.yaml`](../../pocs/2025/2025_hpe-system-management-anonymous-access-hpe-system-management-anonymous-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/hpe-system-management-anonymous.yaml
- https://github.com/securitytest3r/nuclei_templates_work/blob/main/hpe-system-management-anonymous.yaml
- https://support.hpe.com/hpesc/public/docDisplay?docId=c03783952&docLocale=en_US
- https://community.hpe.com/t5/server-management-systems/hp-system-management-homepage-and-ssl-server-allows-anonymous/td-p/6256369
- https://www.rapid7.com/db/modules/exploit/linux/http/hp_system_management/
- https://www.exploit-db.com/exploits/24937
- https://support.hpe.com/hpesc/public/docDisplay?docId=a00026171en_us&page=GUID-243AF2E9-7137-4421-8966-BBD8386CB9D8.html&docLocale=en_US
- https://support.hpe.com/hpesc/public/docDisplay?docId=c03518521&docLocale=en_US
- https://www.brentozar.com/archive/2013/08/how-to-use-hp-system-management-homepage/
- https://www.exploit-db.com/exploits/26420
- https://serverfault.com/questions/892728/how-can-i-get-the-hp-system-management-homepage-to-display-more-than-no-items
- https://buy.hpe.com/us/en/software/infrastructure-management-software/insight-foundation-software/hpe-system-management-homepage-software/p/344313
- https://support.hpe.com/connect/s/softwaredetails?language=en_US&collectionId=MTX-UNITY_C8692
- https://support.hpe.com/connect/s/softwaredetails?language=en_US&collectionId=MTX-efbcca27fdf94714
